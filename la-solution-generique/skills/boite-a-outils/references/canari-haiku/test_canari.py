#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""BANC DU CANARI-HAIKU, a deux polarites.

POURQUOI CE BANC EXISTE SOUS CETTE FORME
-----------------------------------------
Un banc vert qui ne peut pas rougir ne prouve rien. Ici le risque est precis : le canari rend un
verdict a partir de LECTURES de modele, donc un banc branche sur un vrai modele melangerait deux
questions (« la logique de verdict est-elle juste ? » et « ce modele-la lit-il bien ? ») et ne
pourrait trancher ni l'une ni l'autre quand il rougit.

Le banc est donc coupe en deux, et les deux parties ne prouvent pas la meme chose :

  PARTIE A, hermetique (aucun modele, tourne en CI, moins d'une seconde). Un faux transport joue
  les quatre etats du differentiel. Elle prouve que la LOGIQUE DE VERDICT distingue bien
  PROTOCOLE_FLOU de CAS_MAL_CHOISI et de PROTOCOLE_TROMPEUR.

  PARTIE B, vivante (`--live`, environ 5 minutes par temoin sur Ollama local). Elle prouve que le
  differentiel MORD sur de vrais petits modeles, ce qu'aucune simulation ne peut etablir.
  `un rc=0 de deploiement n'est pas une preuve de presence : mesurer l'ETAT servi, pas l'acte.`

CONTROLE D'INERTIE (la partie A se juge elle-meme)
--------------------------------------------------
`test_un_banc_toujours_juste_rend_tout_vert` fait tourner le MEME temoin flou avec un transport
qui repond toujours juste, et EXIGE le vert. C'est le controle qui prouve que le rouge des autres
cas vient des LECTURES et non du texte du temoin : sans lui, un banc qui rougirait sur tout serait
indistinguable d'un banc qui mesure.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from canari import PLACEBO, Erreur, Routeur, mesurer, parser_canari, verdict  # noqa: E402

ICI = Path(__file__).resolve().parent
FAIBLES = ["faible-a", "faible-b"]
FORT = "fort"


class Transport:
    """Faux transport, indexe PAR CAS.

    `table` : modele -> liste d'une entree par cas declare, dans l'ordre du bloc `## CANARI`.
    Une entree est soit une chaine (le modele repond toujours cela a ce cas), soit une liste de
    chaines (une par passe, cyclee) pour simuler une lecture instable.

    Premiere version, corrigee : un compteur d'appels GLOBAL par modele. Les reponses derivaient
    d'un cas au suivant, donc aucun bras n'etait unanime la ou le test l'exigeait, et cinq tests
    rougissaient en parlant du banc au lieu de l'organe. Un faux transport doit exprimer
    l'intention du test litteralement, sinon ses rouges sont illisibles.
    """

    def __init__(self, table: dict[str, list], cas: list[str] | None = None,
                 tombe: set[str] | None = None, placebo: dict[str, list] | None = None):
        self.table = table
        self.cas = cas or []
        self.tombe = tombe or set()
        # Bras PLACEBO. Par defaut le faux transport rend une chaine illisible : cela signifie
        # « ce cas n'est PAS devinable a vide », qui est l'etat normal et celui qu'on veut pour
        # tous les autres tests. Un test dedie fournit un placebo qui repond juste.
        self.placebo = placebo
        self.passes: dict[tuple[str, int], int] = {}

    def _index_du_cas(self, invite: str) -> int:
        situation = invite.split("--- SITUATION ---", 1)[-1].split("--- TA REPONSE", 1)[0].strip()
        for i, c in enumerate(self.cas):
            if c.strip() == situation:
                return i
        raise AssertionError(f"cas introuvable dans le faux transport : {situation!r}")

    def interroger(self, modele: str, invite: str, graine: int) -> str:
        if modele in self.tombe:
            raise Erreur(f"{modele}: injoignable (simule)")
        i = self._index_du_cas(invite)
        if PLACEBO in invite:
            if self.placebo is None:
                return "cas non devinable a vide"      # illisible = ne compte pas
            return self.placebo[modele][i]
        entree = self.table[modele][i]
        if isinstance(entree, str):
            return entree
        n = self.passes.get((modele, i), 0)
        self.passes[(modele, i)] = n + 1
        return entree[n % len(entree)]


def _mesure(fixture: str, table: dict[str, list], **kw) -> dict:
    texte = (ICI / "cas" / fixture).read_text(encoding="utf-8")
    cas = [c["cas"] for c in parser_canari(texte)]
    return mesurer(texte, Transport(table, cas=cas, **kw), FAIBLES, FORT, passes=3)


# --- PARTIE A : la logique de verdict, sans aucun modele ---------------------------------------

def test_un_modele_claude_va_au_cli_et_un_modele_local_a_ollama():
    class Fa:
        def __init__(self, n): self.n, self.vus = n, []
        def interroger(self, modele, invite, graine): self.vus.append(modele); return self.n
    o, c = Fa("ollama"), Fa("cli")
    r = Routeur(o, c)
    assert r.interroger("claude-haiku-5-5", "x", 0) == "cli" and r.interroger("qwen2.5:14b", "x", 0) == "ollama"
    assert c.vus == ["claude-haiku-5-5"] and o.vus == ["qwen2.5:14b"]


def test_le_bloc_canari_est_lu_dans_le_protocole_pas_dans_le_banc():
    """Le critere est IMPORTE. Si ce test casse parce qu'on a change un temoin, c'est le banc qui
    a raison : un juge qui porte sa propre copie du critere diverge au premier changement."""
    cas = parser_canari((ICI / "cas" / "protocole-net.md").read_text(encoding="utf-8"))
    assert len(cas) == 4, f"4 cas declares attendus, {len(cas)} lus"
    assert cas[0]["attendu"] == "BLOQUANT"
    assert {c["attendu"] for c in cas} == {"BLOQUANT", "AVERTIR", "IGNORER"}


JUSTE = ["BLOQUANT", "AVERTIR", "AVERTIR", "IGNORER"]   # une reponse JUSTE par cas des temoins
                                                        # net et flou, qui declarent les memes 4 cas
INSTABLE_A = [["BLOQUANT", "IGNORER", "AVERTIR"]] * 4   # lit autre chose a chaque passe
INSTABLE_B = [["IGNORER", "AVERTIR", "BLOQUANT"]] * 4


def test_verdict_haiku_capable_quand_le_bras_faible_est_fidele():
    r = _mesure("protocole-net.md",
                {"faible-a": JUSTE, "faible-b": JUSTE, "fort": JUSTE})
    assert r["conforme"] is True
    assert [c["verdict"] for c in r["cas"]] == ["HAIKU_CAPABLE"] * 4


def test_verdict_protocole_flou_quand_le_faible_diverge_et_le_fort_trouve():
    """Le bras faible part dans tous les sens, le fort tient bon : le defaut est dans le TEXTE."""
    r = _mesure("protocole-flou.md",
                {"faible-a": INSTABLE_A, "faible-b": INSTABLE_B, "fort": JUSTE})
    assert r["conforme"] is False
    assert [c["verdict"] for c in r["cas"]] == ["PROTOCOLE_FLOU"] * 4


def test_verdict_protocole_trompeur_quand_le_faible_est_stable_mais_faux():
    """L'etat le plus dangereux : stabilite 1.00 sur la MAUVAISE reponse. Un banc qui ne
    mesurerait que la variance rendrait VERT. Ce test est la garde contre ce faux vert."""
    r = _mesure("protocole-net.md", {
        "faible-a": ["IGNORER"] * 4, "faible-b": ["IGNORER"] * 4,  # unanimes, et faux
        "fort": JUSTE,
    })
    premier = r["cas"][0]
    assert premier["stabilite_faible"] == 1.0, "le temoin doit bien etre STABLE"
    assert premier["fidelite_faible"] == 0.0, "et bien etre FAUX"
    assert premier["verdict"] == "PROTOCOLE_TROMPEUR", premier["verdict"]
    assert r["conforme"] is False


def test_verdict_cas_mal_choisi_quand_les_deux_bras_divergent():
    """La distinction que le contrat du 17/07 demandait explicitement. Personne ne derive la
    reponse, donc le defaut est dans le CAS : il sort du denominateur, il ne compte pas contre
    le protocole."""
    r = _mesure("protocole-net.md", {
        "faible-a": INSTABLE_A, "faible-b": INSTABLE_B,
        "fort": [["IGNORER", "BLOQUANT", "AVERTIR"]] * 4,
    })
    verdicts = [c["verdict"] for c in r["cas"]]
    assert "CAS_MAL_CHOISI" in verdicts, verdicts
    assert r["exclus_cas_mal_choisi"] >= 1
    assert r["exclus_cas_mal_choisi"] + r["retenus"] == len(r["cas"])
    # Tous les cas exclus : 0 reussis sur 0 retenus donnerait un VERT PAR VACUITE si le code ne
    # gardait pas explicitement contre le denominateur vide.
    assert r["retenus"] == 0 and r["conforme"] is False, "0 sur 0 ne vaut pas conformite"


def test_une_lecture_illisible_est_une_erreur_pas_un_echec():
    """Regle importee de banc-de-declenchement : conflater 'le modele a repondu a cote' et 'le
    modele s'est trompe' ferait porter au protocole un defaut de parsing."""
    r = _mesure("protocole-net.md", {
        "faible-a": ["je dirais plutot que cela depend"] * 4,   # aucun choix reconnaissable
        "faible-b": JUSTE, "fort": JUSTE,
    })
    assert r["erreurs"] == 12, f"12 lectures illisibles attendues, {r['erreurs']}"
    assert r["cas"][0]["fidelite_faible"] == 1.0, "les lectures VALIDES restent fideles"
    assert r["conforme"] is True, "un bras a moitie illisible ne condamne pas le protocole"


def test_un_bras_injoignable_ne_fabrique_pas_un_verdict():
    r = _mesure("protocole-net.md",
                {"faible-a": JUSTE, "faible-b": JUSTE, "fort": JUSTE}, tombe={"fort"})
    assert all(c["verdict"] == "ERREUR" for c in r["cas"])
    assert r["conforme"] is False, "aucune mesure ne doit valoir conformite"
    # Et surtout : une mesure IMPOSSIBLE se distingue d'un protocole REFUSE. Sans ce drapeau,
    # un serveur de modeles eteint produirait le meme rouge qu'un protocole ambigu, c'est-a-dire
    # un faux rouge par construction, permanent, que l'operateur apprend a ignorer.
    assert r["impossible"] is True, "un bras muet doit dire 'je n'ai pas pu mesurer'"


def test_un_protocole_sans_bloc_canari_est_inconnu_pas_conforme():
    r = mesurer("# un texte sans bloc\n\ndu corps.\n", Transport({}), FAIBLES, FORT, passes=3)
    assert r["testable"] is False
    assert r.get("conforme") is None or r.get("conforme") is False


def test_un_seul_choix_possible_est_refuse_comme_non_testable():
    """Un jeu de cas a reponse unique se devine sans lire le protocole : il rendrait VERT
    n'importe quel texte, y compris une page blanche."""
    texte = "## CANARI\n- cas: peu importe\n  attendu: OUI\n- cas: autre\n  attendu: OUI\n"
    r = mesurer(texte, Transport({}), FAIBLES, FORT, passes=3)
    assert r["testable"] is False
    assert "2 minimum" in r["raison"]


def test_un_banc_toujours_juste_rend_tout_vert():
    """CONTROLE D'INERTIE. Le MEME temoin flou, avec un transport qui repond toujours juste,
    doit etre VERT. S'il rougissait, le rouge des autres tests viendrait du temoin et non des
    lectures, et le banc ne mesurerait rien."""
    r = _mesure("protocole-flou.md",
                {"faible-a": JUSTE, "faible-b": JUSTE, "fort": JUSTE})
    assert r["conforme"] is True, "sans ce vert-la, le rouge des autres cas ne prouve rien"


def test_les_cinq_etats_sont_exhaustifs():
    """Signature : (fid_faible, sta_faible, fid_fort, sta_fort, fid_placebo, seuil)."""
    assert verdict(1.0, 1.0, 1.0, 1.0, 0.0, 1.0) == "HAIKU_CAPABLE"
    assert verdict(0.3, 0.5, 1.0, 1.0, 0.0, 1.0) == "PROTOCOLE_FLOU"
    assert verdict(0.0, 1.0, 1.0, 1.0, 0.0, 1.0) == "PROTOCOLE_TROMPEUR"
    assert verdict(0.3, 0.5, 0.3, 0.5, 0.0, 1.0) == "CAS_MAL_CHOISI"
    assert verdict(1.0, 1.0, 1.0, 1.0, 1.0, 1.0) == "CAS_TROP_FACILE",         "un cas devinable A VIDE ne doit JAMAIS etre credite au protocole"


def test_un_cas_devinable_sans_le_protocole_est_exclu():
    """Le bras placebo. Sans lui, un jeu de cas dont les reponses tiennent aux a priori generaux
    du modele rendrait VERT n'importe quel texte, y compris une page blanche. Mesure du 05/08 qui
    a impose ce bras : 0 cas sur 4 devinable sur le temoin net, mais rien ne le PROUVAIT avant."""
    r = _mesure("protocole-net.md",
                {"faible-a": JUSTE, "faible-b": JUSTE, "fort": JUSTE},
                placebo={"faible-a": JUSTE, "faible-b": JUSTE})
    assert [c["verdict"] for c in r["cas"]] == ["CAS_TROP_FACILE"] * 4
    assert r["retenus"] == 0 and r["conforme"] is False


# --- PARTIE B : la mesure vivante ---------------------------------------------------------------

def live() -> int:
    """Fait tourner les trois temoins sur les VRAIS petits modeles.
    Attendu : NET vert, FLOU rouge, SOURNOIS rouge. Le troisieme est le seul qui prouve que le
    canari voit ce que le gate syntaxique ne voit pas : `engine/haiku_capable_gate.py` declare
    `protocole-sournois.md` CONFORME."""
    from canari import Ollama
    attendus = {"protocole-net.md": True, "protocole-flou.md": False,
                "protocole-sournois.md": False}
    rc = 0
    for fixture, doit_etre_conforme in attendus.items():
        texte = (ICI / "cas" / fixture).read_text(encoding="utf-8")
        r = mesurer(texte, Ollama(), ["llama3.2:3b", "qwen2.5:3b"], "qwen2.5:14b", passes=3)
        obtenu = r.get("conforme")
        etat = "OK " if obtenu is doit_etre_conforme else "RATE"
        print(f"[{etat}] {fixture:26s} conforme={obtenu} attendu={doit_etre_conforme}  "
              f"{r.get('reussis')}/{r.get('retenus')} cas, "
              f"{r.get('exclus_cas_mal_choisi')} exclus, {r.get('erreurs')} erreurs")
        for c in r.get("cas", []):
            print(f"        {c['verdict']:19s} fid_faible={c['fidelite_faible']:.2f} "
                  f"sta_faible={c['stabilite_faible']:.2f} fid_fort={c['fidelite_forte']:.2f} "
                  f"lectures={c['lectures_faibles']}")
        if obtenu is not doit_etre_conforme:
            rc = 1
    return rc


def main() -> int:
    if "--live" in sys.argv:
        return live()
    tests = [(n, o) for n, o in sorted(globals().items())
             if n.startswith("test_") and callable(o)]
    rates = []
    for nom, fn in tests:
        try:
            fn()
            print(f"  ok   {nom}")
        except AssertionError as exc:
            print(f"  RATE {nom} : {exc}")
            rates.append(nom)
    print(f"[banc canari] {len(tests) - len(rates)} sur {len(tests)} tests passent.")
    return 1 if rates else 0


if __name__ == "__main__":
    sys.exit(main())
