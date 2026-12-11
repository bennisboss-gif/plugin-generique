# passation.ps1 -- ACHEMINER un contexte exhaustif (charge binaire incluse) vers une AUTRE conv.
#
# LE PRINCIPE, EN UNE LIGNE : le bus transporte un POINTEUR, jamais une CHARGE.
# Le bus (ntfy/R2) est un canal de MESSAGES : il ne peut pas porter une image, un log de 40 Mo ni
# un dossier. Constat de l'humain (19/07/2026) : « je t'envoyais des screenshots en disant a Haiku de
# les envoyer a l'ID de la conv, mais en realite il extrait seulement le texte et c'est normal, le
# bus n'est pas un hebergeur d'images ». Exact -- et la reponse n'est pas de muscler le bus, c'est
# de poser la charge dans un MAGASIN ADRESSABLE et de ne faire voyager que son ADRESSE.
#
# [noeud] REGLE DE CHOIX (haiku-capable, aucune interpretation) :
#   Qui doit LIRE la charge ?
#     - une conv sur CETTE machine .................. VOIE 1  dossier local        <- ce script
#     - une conv sur un AUTRE noeud de la flotte .... VOIE 2  R2 / partage tailnet
#     - l'humain ou une surface HORS flotte (Chat
#       claude.ai, mobile, autre compte) ............ VOIE 3  R2 + URL
#   Toujours prendre la PORTEE MINIMALE qui couvre le lecteur : moins de portee = moins de
#   transport, moins de dependances, moins d'exposition.
#
# ETAT HONNETE DES VOIES (ne pas se prevaloir de ce qui n'existe pas) -- MAJ 20/07/2026 :
#   VOIE 1 : IMPLEMENTEE ICI et verifiee. C'est la voie PRIVILEGIEE quand le lecteur est local --
#            elle est gratuite (zero transport, zero reseau, zero chiffrement necessaire) et une
#            conv soeur lit les images DIRECTEMENT avec l'outil Read, par chemin.
#   VOIE 2 : COUVERTE depuis le 20/07 par la primitive `engine/r2_put.py` (depot R2 + verification
#            par round-trip sha256), cablee ici par le verbe -Publier. Le noeud pair, qui detient
#            les creds R2_*, lit l'objet PAR SA CLE ; le bus ne porte que la cle et le sha.
#   VOIE 3 : COUVERTE ET DURABLE depuis le 20/07. Mesure : le bucket est PRIVE, un GET anonyme
#            sur l'URL canonique est REFUSE -- l'URL nue ne s'ouvre pas depuis un mobile ni
#            depuis claude.ai. Le vehicule reel est une URL SIGNEE (-Publier -Signer), ecrite
#            DANS UN FICHIER, jamais affichee. Elle vit 7 JOURS par defaut (le MAXIMUM de SigV4,
#            mesure : 7 j -> HTTP 200 ; 8 j -> HTTP 400), puis l'acces MEURT TOUT SEUL.
#            Arbitrage TRANCHE (signal ...voie3-lecture-anonyme-durable.md) : pas de bucket
#            public. On garde un bucket prive, un seul jeu de creds, et une expiration par
#            CONSTRUCTION plutot qu'une purge a ecrire et a surveiller.
#            LE CONTENU SENSIBLE SE CHIFFRE AVANT DEPOT : l'URL signee protege l'ACCES, pas le
#            contenu -- une URL qui fuite est une charge lue.
#
# Per-user, Avast-safe (aucun -ExecutionPolicy, aucun re-spawn de powershell.exe), sans effet de
# bord hors du dossier de passation.

[CmdletBinding(DefaultParameterSetName = 'Lister')]
param(
  [Parameter(ParameterSetName = 'Nouvelle', Mandatory = $true)][string]$Nouvelle,
  [Parameter(ParameterSetName = 'Nouvelle')][string]$Titre,

  [Parameter(ParameterSetName = 'Ajouter', Mandatory = $true)][string[]]$Ajouter,
  [Parameter(ParameterSetName = 'Ajouter', Mandatory = $true)][string]$Vers,

  [Parameter(ParameterSetName = 'Capturer', Mandatory = $true)][string]$Capturer,
  [Parameter(ParameterSetName = 'Capturer')][string]$Fenetre,
  [Parameter(ParameterSetName = 'Capturer')][string]$FenetreArgs,
  [Parameter(ParameterSetName = 'Capturer')][string]$Nom,

  [Parameter(ParameterSetName = 'Publier', Mandatory = $true)][string]$Publier,
  [Parameter(ParameterSetName = 'Publier')][switch]$Signer,
  # 0 = "non precise" -> on retombe sur $EXPIRE_VOIE3_DEFAUT (defini plus bas). Le sentinelle
  # existe parce qu'un bloc param() de PowerShell ne peut PAS lire une variable du corps du
  # script : sans lui, la duree serait un litteral nu duplique, donc une 2e verite.
  [Parameter(ParameterSetName = 'Publier')][int]$Expire = 0,

  [Parameter(ParameterSetName = 'Lister')][switch]$Lister
)

$ErrorActionPreference = 'Stop'
$RACINE = '[racine-locale]'

# Duree de vie des URLs signees de la VOIE 3. La borne vient de SigV4 (parametre X-Amz-Expires) :
# 7 jours MAXIMUM, ce n'est pas un reglage maison. Mesure du 20/07/2026 sur R2, GET anonyme :
# 604800 s -> HTTP 200 octets identiques ; 691200 s -> HTTP 400 InvalidArgument. La generation,
# elle, reussit dans les deux cas -- d'ou le controle explicite ci-dessous.
# Miroir de EXPIRE_MAX_SIGV4 / EXPIRE_VOIE3_DEFAUT dans engine\r2_put.py, qui fait foi.
$EXPIRE_MAX_SIGV4    = 604800
$EXPIRE_VOIE3_DEFAUT = $EXPIRE_MAX_SIGV4

function Slug([string]$s) {
  $s = $s -replace '[^\w\- ]', '' -replace '\s+', '-'
  return $s.ToLower().Trim('-')
}

function Dossier-De([string]$slug) {
  # tolere le slug NU ('poseur-logo-dpi') ou DATE ('2026-07-19-poseur-logo-dpi') : on cherche le
  # plus recent qui matche, pour qu'une conv n'ait pas a connaitre la date exacte.
  if (Test-Path (Join-Path $RACINE $slug)) { return (Join-Path $RACINE $slug) }
  $m = @(Get-ChildItem $RACINE -Directory -ErrorAction SilentlyContinue |
         Where-Object { $_.Name -like "*$slug*" } | Sort-Object Name -Descending)
  if ($m.Count -gt 0) { return $m[0].FullName }
  throw "Aucune passation ne correspond a '$slug'. Lance -Lister pour voir ce qui existe."
}

# ============================== NOUVELLE PASSATION ==============================================
if ($PSCmdlet.ParameterSetName -eq 'Nouvelle') {
  $nom = '{0}-{1}' -f (Get-Date -Format 'yyyy-MM-dd'), (Slug $Nouvelle)
  $P = Join-Path $RACINE $nom
  New-Item -ItemType Directory -Force -Path (Join-Path $P 'captures') | Out-Null

  # Le harnais de capture silencieuse VOYAGE AVEC la passation : la conv qui reprend n'a rien a
  # reconstruire, et surtout elle n'a aucune excuse pour afficher une fenetre a l'ecran de l'humain.
  #
  # DEFAUT CORRIGE (constate 3 h apres la 1re livraison, 19/07) : une copie embarquee devient un
  # FORK PERIME des que l'amont bouge -- et il bouge. Une session soeur a reecrit ce harnais
  # (619 lignes d'ecart en trois heures : il "mentait sous PowerShell 7") pendant que la passation
  # en portait une copie figee, silencieusement fausse. Une conv qui reprend aurait fait confiance
  # a l'outil embarque. On copie DONC en HORODATANT [noeud] SOURCE : le stamp rend la peremption
  # DETECTABLE. Le canonique reste la seule verite ; la copie n'est qu'un filet.
  $harnais = Join-Path $PSScriptRoot '..\sdi-empaquetage\capture-silencieuse.ps1'
  if (Test-Path $harnais) {
    Copy-Item $harnais (Join-Path $P 'capture-silencieuse.ps1') -Force
    $sha = (Get-FileHash $harnais -Algorithm SHA256).Hash.Substring(0, 16)
    $canon = (Resolve-Path $harnais).Path
@"
OUTIL EMBARQUE : capture-silencieuse.ps1
  copie le    : $(Get-Date -Format 'dd/MM/yyyy HH:mm')
  sha256[:16] : $sha
  CANONIQUE   : $canon

Cette copie est un INSTANTANE. Le canonique peut avoir bouge depuis -- c'est DEJA arrive (619
lignes en 3 h). AVANT de t'en servir, compare :
  (Get-FileHash '$canon' -Algorithm SHA256).Hash.Substring(0,16)
Empreinte differente de $sha -> la copie est PERIMEE : recopie le canonique par-dessus.
Le canonique fait foi, toujours.
"@ | Set-Content (Join-Path $P 'OUTILS.txt') -Encoding UTF8
  }

  $squelette = Join-Path $P 'LIRE-MOI.md'
  if (-not (Test-Path $squelette)) {
    $t = if ($Titre) { $Titre } else { $Nouvelle }
@"
# PASSATION -- $t

> **Tu es la conv qui reprend.** Ce dossier contient TOUT le necessaire. Tu n'as rien a
> reconstruire, rien a deviner, rien a demander a l'humain. Lis-le en entier, puis execute.

| | |
|---|---|
| **Emetteur** | (application + variante + machine, ex. Claude Code CLI sur [noeud] ([noeud])), session (id) |
| **Destinataire** | (qui doit reprendre) |
| **Depose le** | $(Get-Date -Format 'dd/MM/yyyy') |
| **Chemin canonique** | ``$P`` |

---

## GESTE 0 -- A EXECUTER AVANT D'ECRIRE UNE SEULE LIGNE

Sonde de swarm (plusieurs sessions tournent en parallele sur ce noeud) :

``````bash
cd [racine-locale] && git fetch origin main -q && git log --oneline --since=1.day origin/main -- <chemin-du-chantier>
``````

Sortie vide -> personne n'y a touche, avance. Non vide -> LIS ces commits (``git show <sha>``)
AVANT d'ecrire, puis tranche : porter par-dessus, ou deposer un signal.

Ne travaille JAMAIS dans ``[racine-locale]`` : cree ton worktree.

---

## 1. CE QU'IL FAUT FAIRE

(la tache, sans ambiguite)

## 2. CE QUI EST DEJA [noeud]

(fichiers de ``captures\``, etat, derniers commits -- les images se lisent DIRECTEMENT avec Read)

## 3. LES BOUTONS A TOURNER

(fichier + symbole exact + valeur actuelle, jamais "quelque part dans le code")

## 4. LES GARDES -- CE QU'IL EST INTERDIT DE CASSER

(bancs a rejouer avec la commande exacte + la sortie ATTENDUE, interdits fermes)

## 5. CONTEXTE LIE (pour comprendre, pas a refaire)

(briefs verbatim de l'humain, decisions deja prises, pieges deja payes)

## 6. QUAND TU AS FINI

(preuve a produire, deploiement, push VERIFIE, annonce sur le bus)
"@ | Set-Content $squelette -Encoding UTF8
  }

  # Raccourci Bureau : un artefact range profond doit TOUJOURS avoir son acces en un clic.
  $lnk = Join-Path ([Environment]::GetFolderPath('Desktop')) ("PASSATION {0}.lnk" -f (Slug $Nouvelle))
  $sh = New-Object -ComObject WScript.Shell
  $s = $sh.CreateShortcut($lnk)
  $s.TargetPath = $P
  $s.Description = "Dossier de passation : $Nouvelle"
  $s.Save()

  Write-Output "PASSATION CREEE"
  Write-Output "  dossier   : $P"
  Write-Output "  brief     : $squelette   <- REMPLIS-LE, c'est lui qui porte tout"
  Write-Output "  raccourci : $lnk"
  Write-Output ""
  Write-Output "MESSAGE A POSTER SUR LE BUS (pointeur, jamais la charge) :"
  Write-Output "-----------------------------------------------------------"
  Write-Output "PASSATION A PRENDRE -- $(if($Titre){$Titre}else{$Nouvelle})"
  Write-Output ""
  Write-Output "POUR QUI : toute conv Claude Code CLI sur $env:COMPUTERNAME disponible."
  Write-Output ""
  Write-Output "GESTE 1 (et le seul a retenir) : lis ce fichier EN ENTIER, il contient tout."
  Write-Output "  $squelette"
  Write-Output ""
  Write-Output "Le dossier porte aussi les captures (captures\\, lisibles directement avec Read,"
  Write-Output "meme machine) et le harnais capture-silencieuse.ps1. Rien a reconstruire."
  Write-Output "-----------------------------------------------------------"
  exit 0
}

# ============================== AJOUTER UNE CHARGE ==============================================
if ($PSCmdlet.ParameterSetName -eq 'Ajouter') {
  $P = Dossier-De $Vers
  $dest = Join-Path $P 'captures'
  New-Item -ItemType Directory -Force -Path $dest | Out-Null
  foreach ($f in $Ajouter) {
    if (-not (Test-Path $f)) { Write-Output "ABSENT (ignore) : $f"; continue }
    $cible = Join-Path $dest (Split-Path $f -Leaf)
    Copy-Item $f $cible -Force
    $sha = (Get-FileHash $cible -Algorithm SHA256).Hash.Substring(0, 16)
    Write-Output ("AJOUTE  {0,-42} sha256[:16]={1}  {2:N0} o" -f (Split-Path $cible -Leaf), $sha, (Get-Item $cible).Length)
  }
  Write-Output ""
  Write-Output "Dans le brief, pointe-les par CHEMIN : $dest"
  exit 0
}

# ============================== CAPTURER (silencieux) ===========================================
if ($PSCmdlet.ParameterSetName -eq 'Capturer') {
  $P = Dossier-De $Capturer
  $dest = Join-Path $P 'captures'
  New-Item -ItemType Directory -Force -Path $dest | Out-Null
  $nomFichier = if ($Nom) { $Nom } else { "capture-$(Get-Date -Format 'HHmmss').png" }
  if ($nomFichier -notmatch '\.png$') { $nomFichier += '.png' }
  $sortie = Join-Path $dest $nomFichier

  if ($Fenetre) {
    # Fenetre d'une APPLICATION : bureau Windows separe, RIEN ne s'affiche a l'ecran de l'humain.
    $h = Join-Path $P 'capture-silencieuse.ps1'
    if (-not (Test-Path $h)) { $h = Join-Path $PSScriptRoot '..\sdi-empaquetage\capture-silencieuse.ps1' }
    if (-not (Test-Path $h)) { throw "Harnais capture-silencieuse.ps1 introuvable : ni dans la passation, ni dans sdi-empaquetage." }
    & powershell.exe -NoProfile -STA -File $h -Exe $Fenetre -Args $FenetreArgs -Sortie $sortie
  } else {
    # ECRAN ENTIER : sert au troubleshoot d'un noeud (voir ce que l'humain voit).
    Add-Type -AssemblyName System.Drawing, System.Windows.Forms
    Add-Type -Namespace PSN -Name D -MemberDefinition '[DllImport("user32.dll")] public static extern bool SetProcessDPIAware();' -ErrorAction SilentlyContinue
    try { [void][PSN.D]::SetProcessDPIAware() } catch { }
    $b = [Windows.Forms.SystemInformation]::VirtualScreen
    $bmp = New-Object Drawing.Bitmap($b.Width, $b.Height)
    $g = [Drawing.Graphics]::FromImage($bmp)
    $g.CopyFromScreen($b.X, $b.Y, 0, 0, $bmp.Size)
    $g.Dispose()
    $bmp.Save($sortie, [Drawing.Imaging.ImageFormat]::Png)
    $bmp.Dispose()
    Write-Output "Ecran capture : $($b.Width)x$($b.Height)"
  }

  if (Test-Path $sortie) {
    $sha = (Get-FileHash $sortie -Algorithm SHA256).Hash.Substring(0, 16)
    Write-Output ("OK  {0}  sha256[:16]={1}  {2:N0} o" -f $sortie, $sha, (Get-Item $sortie).Length)
    Write-Output "Une conv sur CETTE machine la lit directement : Read '$sortie'"
  } else {
    Write-Output "ECHEC : aucun fichier produit. Ne conclus RIEN d'une capture absente."
    exit 1
  }
  exit 0
}

# ============================== PUBLIER (voies 2 et 3) =========================================
# Pousse TOUTE la passation sur R2 via engine/r2_put.py (depot verifie par round-trip sha256) et
# imprime le message de bus pret a poster. Le bus porte les CLES, jamais les octets.
if ($PSCmdlet.ParameterSetName -eq 'Publier') {
  $P = Dossier-De $Publier
  $slug = Split-Path $P -Leaf

  # Resolution du sentinelle, puis garde. On refuse ICI une duree hors borne : r2_put la
  # refuserait aussi, mais echouer au plus tot evite de deposer N fichiers avant de l'apprendre.
  if ($Expire -le 0) { $Expire = $EXPIRE_VOIE3_DEFAUT }
  if ($Expire -gt $EXPIRE_MAX_SIGV4) {
    throw "-Expire $Expire s depasse la borne SigV4 ($EXPIRE_MAX_SIGV4 s = 7 jours). L'URL serait GENEREE mais R2 la refuserait a l'ouverture (HTTP 400) : le lecteur recevrait un lien mort."
  }
  # On resout la primitive RELATIVEMENT au script d'abord : ce fichier vit dans
  # <repo>\skills\coffre-a-pieces\, donc ..\..\engine\r2_put.py. Ainsi le verbe marche depuis un
  # WORKTREE ou une copie, et pas seulement depuis le repo canonique (qui reste le repli).
  $rp = $null
  foreach ($c in @((Join-Path $PSScriptRoot '..\..\engine\r2_put.py'),
                   '[racine-locale]')) {
    if (Test-Path $c) { $rp = (Resolve-Path $c).Path; break }
  }
  if (-not $rp) {
    throw "Primitive r2_put.py introuvable (ni ..\..\engine\ depuis $PSScriptRoot, ni [racine-locale]). Repo absent ou deplace ?"
  }

  # EXCLUSION CRITIQUE de _urls-signees\ : ce dossier contient les URLs SIGNEES, qui sont des
  # SECRETS (quiconque les detient lit la charge). Les publier reviendrait a deposer la cle de la
  # serrure a cote de la porte -- et un run precedent l'a REELLEMENT fait avant cette garde.
  # OUTILS.txt est exclu comme avant (metadonnee locale de fraicheur, cf. commit f4e9c317).
  $fichiers = @(Get-ChildItem $P -Recurse -File | Where-Object {
      $_.Name -ne 'OUTILS.txt' -and $_.FullName -notmatch '\\_urls-signees\\'
    })
  if ($fichiers.Count -eq 0) { Write-Output "Passation VIDE : rien a publier."; exit 1 }

  $ok = @(); $ko = @(); $urlsAttendues = @{}
  foreach ($f in $fichiers) {
    $rel = $f.FullName.Substring($P.Length).TrimStart('\') -replace '\\', '/'
    $args = @($rp, $f.FullName, '--prefix', "passation/$slug/")
    if ($Signer) {
      $dossierUrl = Join-Path $P '_urls-signees'
      New-Item -ItemType Directory -Force -Path $dossierUrl | Out-Null
      $cibleUrl = Join-Path $dossierUrl ($f.Name + '.url')
      $urlsAttendues[$rel] = $cibleUrl
      $args += @('--presign-to', $cibleUrl, '--presign-expire', "$Expire")
    }
    # GARDE : $ErrorActionPreference='Stop' (en tete de script) transforme la MOINDRE ligne de
    # stderr d'un exe natif en NativeCommandError fatal -- or r2_put ecrit sur stderr des notes
    # LEGITIMES (confirmation du presign). On repasse donc en Continue le temps de l'appel et on
    # juge sur $LASTEXITCODE, seul verdict fiable. Les lignes stderr fusionnees arrivent en
    # ErrorRecord : on les normalise en chaines avant de filtrer, sinon le tri du JSON derape.
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $sortie = @(& python @args 2>&1 | ForEach-Object { $_.ToString() })
    $code = $LASTEXITCODE
    $ErrorActionPreference = $prev
    if ($code -eq 0) {
      $j = ($sortie | Where-Object { $_ -notmatch '^\[r2_put\]' }) -join "`n" | ConvertFrom-Json
      $ok += [pscustomobject]@{ rel = $rel; key = $j.key; sha = $j.sha256.Substring(0, 16); o = $j.octets }
      Write-Output ("PUBLIE  {0,-38} sha256[:16]={1}  {2:N0} o" -f $rel, $j.sha256.Substring(0, 16), $j.octets)
    } else {
      # DEGRADATION HONNETE : on n'interrompt pas, mais on ne maquille aucun echec.
      $ko += $rel
      Write-Output ("ECHEC   {0,-38} -> {1}" -f $rel, ($sortie -join ' '))
    }
  }

  Write-Output ""
  if ($ko.Count -gt 0) {
    Write-Output "ATTENTION : $($ko.Count) fichier(s) NON publie(s) -- ne pas annoncer la passation comme complete."
    $ko | ForEach-Object { Write-Output "   MANQUE : $_" }
    Write-Output ""
  }
  if ($ok.Count -eq 0) { Write-Output "Aucun fichier publie. Rien a annoncer."; exit 1 }

  # ASSERTION DE LIVRAISON : r2_put rend 0 des lors que le DEPOT est prouve, meme si le presign
  # a echoue ensuite (creds lisibles mais duree refusee, disque plein...). Sans ce controle, on
  # annoncerait une voie 3 "livree" alors qu'aucune URL n'existe -- et l'humain le decouvrirait en
  # cliquant. On verifie donc que le fichier promis EXISTE et n'est pas vide.
  $urlsManquantes = @()
  if ($Signer) {
    foreach ($x in $ok) {
      $u = $urlsAttendues[$x.rel]
      if (-not $u -or -not (Test-Path $u) -or (Get-Item $u).Length -eq 0) { $urlsManquantes += $x.rel }
    }
    if ($urlsManquantes.Count -gt 0) {
      Write-Output "ATTENTION : $($urlsManquantes.Count) fichier(s) DEPOSE(s) mais SANS URL signee -- la voie 3 n'est PAS livree pour eux."
      $urlsManquantes | ForEach-Object { Write-Output "   SANS URL : $_" }
      Write-Output ""
    }
  }

  Write-Output "--- MESSAGE DE BUS (le bus porte les CLES, jamais les octets) ---"
  Write-Output "PASSATION '$slug' publiee sur R2 (bucket [bucket]), depot VERIFIE par round-trip sha256."
  Write-Output "Recuperation depuis un noeud de la flotte (creds R2_* requis), une ligne :"
  Write-Output "  python -c ""import sys;sys.path.insert(0,r'[racine-locale]');import r2_put as r;c=r.load_creds();open('<sortie>','wb').write(r.make_client(c).get_object(Bucket=c['bucket'],Key='<cle>')['Body'].read())"""
  foreach ($x in $ok) { Write-Output ("  {0,-38} {1}  sha[:16]={2}" -f $x.rel, $x.key, $x.sha) }
  if ($Signer) {
    $jours = [math]::Round($Expire / 86400, 1)
    Write-Output ""
    Write-Output "VOIE 3 -- URLs signees ecrites dans : $(Join-Path $P '_urls-signees')"
    Write-Output "Valables $Expire s (~$jours jours). Un lecteur HORS flotte (l'humain sur mobile, une"
    Write-Output "conv claude.ai, un autre compte) les ouvre SANS aucun credential."
    Write-Output "ELLES NE SONT PAS AFFICHEES ICI et se traitent COMME UN SECRET : quiconque les"
    Write-Output "obtient lit la charge. Ne les colle ni dans un log, ni dans un commit, ni sur le bus."
    Write-Output "Passe l'echeance, l'acces MEURT TOUT SEUL -- l'expiration EST la revocation."
    Write-Output "CONTENU SENSIBLE : il doit deja etre CHIFFRE avant depot. L'URL protege l'acces,"
    Write-Output "pas le contenu."
  } else {
    Write-Output ""
    Write-Output "Lecteur HORS flotte (mobile, claude.ai) : le bucket est PRIVE, ces URLs ne"
    Write-Output "s'ouvriront PAS. Relancer avec -Signer pour produire des URLs signees."
  }
  exit 0
}

# ============================== LISTER ==========================================================
if (-not (Test-Path $RACINE)) { Write-Output "Aucune passation (racine absente : $RACINE)"; exit 0 }
$d = @(Get-ChildItem $RACINE -Directory -ErrorAction SilentlyContinue | Sort-Object Name -Descending)
if ($d.Count -eq 0) { Write-Output "Aucune passation dans $RACINE"; exit 0 }
Write-Output "PASSATIONS ($RACINE)"
foreach ($x in $d) {
  $n = @(Get-ChildItem $x.FullName -Recurse -File).Count
  $age = [int]((Get-Date) - $x.LastWriteTime).TotalHours
  $brief = if (Test-Path (Join-Path $x.FullName 'LIRE-MOI.md')) { 'brief OK' } else { 'BRIEF MANQUANT' }
  Write-Output ("  {0,-46} {1,3} fichier(s)  {2,4} h  {3}" -f $x.Name, $n, $age, $brief)
}
