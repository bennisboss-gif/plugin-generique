# CAPTURE SILENCIEUSE D'UNE FENETRE -- zero fenetre qui flashe a l'ecran de l'utilisateur.
#
# POURQUOI (ordre 19/07/2026, apres 5 ouvertures visibles pendant le chantier DPI) :
# verifier une interface graphique EXIGE de l'afficher, mais RIEN n'oblige a l'afficher SUR LE
# BUREAU DE L'UTILISATEUR. La regle "execution silencieuse / zero fenetre qui flashe" tient donc
# sans rien compromettre sur la fidelite de la verification.
#
# CE QUI NE MARCHE PAS (deja paye, ne pas y revenir) :
#   - `-WindowStyle Hidden` : sous Win32 la PREMIERE fenetre d'un process herite du wShowWindow du
#     STARTUPINFO -> ca masque le FORMULAIRE. On ne capture plus rien et on croit l'appli cassee.
#   - deplacer la fenetre hors-ecran : elle flashe AVANT d'etre deplacee. Le mal est fait.
#
# CE QUI MARCHE : un BUREAU (desktop) Windows separe, cree pour l'occasion et jamais bascule a
# l'ecran. Le process enfant y est lance via STARTUPINFO.lpDesktop -- toutes ses fenetres naissent
# [noeud]-BAS. On les recense avec EnumDesktopWindows et on les dessine avec PrintWindow, qui rend une
# fenetre sans exiger qu'elle soit visible. L'utilisateur ne voit jamais rien.
#
# Tout est en C# compile : les structures STARTUPINFO / CreateProcess sont trop pointilleuses
# pour du P/Invoke PowerShell a la main (et une closure PowerShell dans un callback natif perd ses
# affectations -- piege deja paye pendant ce meme chantier).
#
# ------------------------------------------------------------------------------------------------
# MODE SEQUENCE (-Images N, ajout du 19/07/2026, ordre le meme jour, quelques heures apres)
#
# POURQUOI CE MODE EXISTE : ce script, en mode 1 image, a servi a valider un livrable ANIME (un logo
# qui se reveille au passage d'une barre, une pulsation, une progression). Une image FIGEE ne prouve
# RIEN d'un mouvement -- l'humain a du signaler lui-meme qu'il n'avait jamais vu bouger ce qu'on
# s'appretait a figer. La capture silencieuse avait donc resolu "ne pas faire flasher", et cree du
# meme coup un nouveau faux-positif : la preuve figee d'une chose qui bouge.
#
# CE QU'IL PRODUIT : N images de la MEME fenetre vivante, prises a intervalle regulier (un seul
# lancement -- c'est le TEMPS qui passe, pas l'application qu'on relance), plus un lecteur .html
# AUTONOME (images en base64, zero dependance, ouvrable d'un double-clic) ou l'humain voit BOUGER le
# rendu, dans sa technologie CIBLE, AVANT qu'on le fige.
#
# [noeud] GARDE QUI COMPTE (jumelle de la garde "capture quasi vide") : si toutes les images sont
# IDENTIQUES, l'animation n'est PAS prouvee -- on le DECLARE, au lieu de livrer une sequence inerte
# qui a l'air d'une preuve. Une sequence qui ne bouge pas est un echec de mesure, exactement comme
# un PNG noir. Sans cette garde, le mode sequence serait vert a vide.
# ------------------------------------------------------------------------------------------------

param(
  [Parameter(Mandatory = $true)][string]$Exe,
  [Parameter(Mandatory = $true)][string]$Args,
  [Parameter(Mandatory = $true)][string]$Sortie,
  [int]$TimeoutMs = 20000,
  [int]$StabilisationMs = 1500,
  # 1 = comportement historique inchange (une image). >1 = mode sequence + lecteur .html.
  [int]$Images = 1,
  [int]$IntervalMs = 200
)

Add-Type -AssemblyName System.Drawing

# JEU DE REFERENCES, par edition de PowerShell (mesure du 19/07/2026, pas une supposition) :
#   - Windows PowerShell 5.1 (.NET Framework) : 'System.Drawing' suffit, tout le socle est implicite.
#   - PowerShell 7 (.NET Core) : System.Drawing est ECLATE (Common + Primitives) ET fournir
#     -ReferencedAssemblies REMPLACE le jeu par defaut -- il faut donc renommer le socle
#     (System.Runtime, Collections, Threading[.Thread], InteropServices, netstandard), sinon
#     'Thread', 'List<>' et 'HashSet<>' deviennent introuvables alors que le `using` est present.
# Sans ce partage, le script ne compilait pas du tout sous pwsh 7 -- panne silencieuse a l'usage.
if ($PSVersionTable.PSEdition -eq 'Core') {
  # GDI+ vit dans des assemblies PRIVEES (System.Private.Windows.GdiPlus/.Core) qui ne se chargent
  # qu'a l'USAGE reel : on EXERCE donc Graphics+GetHdc ici pour les faire apparaitre, sinon
  # Graphics.FromImage ne compile pas (CS0012 sur IGraphics / IHdcContext).
  $bmpAmorce = New-Object Drawing.Bitmap 4, 4
  $gAmorce = [Drawing.Graphics]::FromImage($bmpAmorce)
  $hdcAmorce = $gAmorce.GetHdc(); $gAmorce.ReleaseHdc($hdcAmorce)
  $gAmorce.Dispose(); $bmpAmorce.Dispose()

  # Les CHEMINS pour ce que le socle nomme ne couvre pas ; les NOMS pour le reste. Surtout PAS
  # System.Private.CoreLib par chemin : le referencer casse le transfert de type et 'List<>' /
  # 'HashSet<>' redeviennent introuvables (mesure faite, pas une intuition).
  $refsCap = @([System.Drawing.Bitmap].Assembly.Location, [System.Drawing.Color].Assembly.Location)
  $refsCap += @([AppDomain]::CurrentDomain.GetAssemblies() |
                Where-Object { -not $_.IsDynamic -and $_.Location -and
                               $_.FullName -match 'System\.Private\.Windows' } |
                ForEach-Object { $_.Location })
  $refsCap = ($refsCap | Sort-Object -Unique) +
             @('System.Runtime', 'System.Collections', 'System.Threading', 'System.Threading.Thread',
               'System.Runtime.InteropServices', 'System.Runtime.Extensions', 'netstandard')
} else {
  $refsCap = @('System.Drawing')
}

if (-not ([Type]::GetType('[noeud].SilentCap'))) {
Add-Type -ReferencedAssemblies $refsCap -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Imaging;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;

namespace [noeud] {
public static class SilentCap {
  [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)]
  struct STARTUPINFO {
    public int cb; public string lpReserved; public string lpDesktop; public string lpTitle;
    public int dwX, dwY, dwXSize, dwYSize, dwXCountChars, dwYCountChars, dwFillAttribute, dwFlags;
    public short wShowWindow, cbReserved2;
    public IntPtr lpReserved2, hStdInput, hStdOutput, hStdError;
  }
  [StructLayout(LayoutKind.Sequential)]
  struct PROCESS_INFORMATION { public IntPtr hProcess, hThread; public int dwProcessId, dwThreadId; }
  [StructLayout(LayoutKind.Sequential)]
  public struct RECT { public int Left, Top, Right, Bottom; }

  delegate bool EnumProc(IntPtr h, IntPtr l);

  [DllImport("user32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
  static extern IntPtr CreateDesktop(string name, IntPtr dev, IntPtr devmode, int flags, uint access, IntPtr sa);
  [DllImport("user32.dll")] static extern bool CloseDesktop(IntPtr h);
  [DllImport("user32.dll")] static extern bool EnumDesktopWindows(IntPtr hDesk, EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetWindowTextW(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern int GetWindowThreadProcessId(IntPtr h, out int pid);
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
  static extern bool CreateProcessW(string app, StringBuilder cmd, IntPtr pa, IntPtr ta, bool inherit,
                                    uint flags, IntPtr env, string cwd, ref STARTUPINFO si, out PROCESS_INFORMATION pi);
  [DllImport("kernel32.dll")] static extern bool TerminateProcess(IntPtr h, uint code);
  [DllImport("kernel32.dll")] static extern bool CloseHandle(IntPtr h);

  const uint GENERIC_ALL = 0x10000000;
  const uint CREATE_NEW_CONSOLE = 0x00000010;
  const uint CREATE_NO_WINDOW  = 0x08000000;

  static IntPtr _found;
  static int _wantPid;

  static bool Collect(IntPtr h, IntPtr l) {
    int pid; GetWindowThreadProcessId(h, out pid);
    if (pid != _wantPid || !IsWindowVisible(h)) return true;
    var sb = new StringBuilder(512);
    GetWindowTextW(h, sb, 512);
    if (sb.Length == 0) return true;
    RECT r; GetWindowRect(h, out r);
    if ((r.Right - r.Left) < 120 || (r.Bottom - r.Top) < 80) return true;  // ecarte les fenetres techniques
    _found = h;
    return false;
  }

  /// Lance <exe args> sur un bureau INVISIBLE, capture sa fenetre principale, tue le process.
  /// Rend le libelle du resultat (dimensions reelles) ou leve.
  public static string Capture(string exe, string args, string outPng, int timeoutMs, int settleMs) {
    string deskName = "LSCap" + Guid.NewGuid().ToString("N").Substring(0, 8);
    IntPtr hDesk = CreateDesktop(deskName, IntPtr.Zero, IntPtr.Zero, 0, GENERIC_ALL, IntPtr.Zero);
    if (hDesk == IntPtr.Zero)
      throw new Exception("CreateDesktop a echoue (err " + Marshal.GetLastWin32Error() + ")");

    var si = new STARTUPINFO();
    si.cb = Marshal.SizeOf(typeof(STARTUPINFO));
    si.lpDesktop = deskName;                 // <-- [noeud] cle : les fenetres naissent sur CE bureau
    var pi = new PROCESS_INFORMATION();
    var cmd = new StringBuilder("\"" + exe + "\" " + args);

    if (!CreateProcessW(null, cmd, IntPtr.Zero, IntPtr.Zero, false,
                        CREATE_NO_WINDOW, IntPtr.Zero, null, ref si, out pi)) {
      int e = Marshal.GetLastWin32Error();
      CloseDesktop(hDesk);
      throw new Exception("CreateProcess a echoue (err " + e + ")");
    }

    try {
      _wantPid = pi.dwProcessId;
      _found = IntPtr.Zero;
      int waited = 0;
      while (waited < timeoutMs) {
        Thread.Sleep(250); waited += 250;
        _found = IntPtr.Zero;
        EnumDesktopWindows(hDesk, Collect, IntPtr.Zero);
        if (_found != IntPtr.Zero) break;
      }
      if (_found == IntPtr.Zero)
        throw new Exception("aucune fenetre exploitable pour le pid " + pi.dwProcessId +
                            " apres " + (timeoutMs / 1000) + " s");

      Thread.Sleep(settleMs);   // laisse le rendu se poser

      RECT r; GetWindowRect(_found, out r);
      int w = r.Right - r.Left, h = r.Bottom - r.Top;

      // PW_RENDERFULLCONTENT (2) passe par DWM et rend le contenu compose. S'il rend une image
      // vide (possible sur un bureau jamais affiche), on retombe sur le rendu classique (0).
      // On MESURE le resultat au lieu de le supposer : une capture noire est un echec, pas un succes.
      Bitmap bmp = Grab(_found, w, h, 2);
      if (Vide(bmp)) { bmp.Dispose(); bmp = Grab(_found, w, h, 0); }
      bool vide = Vide(bmp);
      bmp.Save(outPng, ImageFormat.Png);
      bmp.Dispose();
      return w + "x" + h + (vide ? "  [ATTENTION : capture quasi vide]" : "  [contenu present]");
    } finally {
      try { TerminateProcess(pi.hProcess, 0); } catch {}
      CloseHandle(pi.hThread); CloseHandle(pi.hProcess);
      CloseDesktop(hDesk);
    }
  }

  /// MODE SEQUENCE : meme protocole (bureau invisible, un seul lancement), mais on dessine la
  /// fenetre N fois a intervalle regulier pour capter ce qui BOUGE. Rend une ligne par image ;
  /// la derniere ligne est le VERDICT D'ANIMATION.
  ///
  /// Note de fidelite : les images viennent de la fenetre REELLE, dans sa technologie cible
  /// (WinForms/GDI+ : detourage alpha, anti-aliasing des polices, DPI). C'est ce qui distingue
  /// cette sequence d'une maquette web -- elle prouve le rendu qu'on va effectivement figer.
  public static string[] CaptureSeq(string exe, string args, string outDir, string prefix,
                                    int timeoutMs, int settleMs, int frames, int intervalMs) {
    string deskName = "LSCap" + Guid.NewGuid().ToString("N").Substring(0, 8);
    IntPtr hDesk = CreateDesktop(deskName, IntPtr.Zero, IntPtr.Zero, 0, GENERIC_ALL, IntPtr.Zero);
    if (hDesk == IntPtr.Zero)
      throw new Exception("CreateDesktop a echoue (err " + Marshal.GetLastWin32Error() + ")");

    var si = new STARTUPINFO();
    si.cb = Marshal.SizeOf(typeof(STARTUPINFO));
    si.lpDesktop = deskName;
    var pi = new PROCESS_INFORMATION();
    var cmd = new StringBuilder("\"" + exe + "\" " + args);

    if (!CreateProcessW(null, cmd, IntPtr.Zero, IntPtr.Zero, false,
                        CREATE_NO_WINDOW, IntPtr.Zero, null, ref si, out pi)) {
      int e = Marshal.GetLastWin32Error();
      CloseDesktop(hDesk);
      throw new Exception("CreateProcess a echoue (err " + e + ")");
    }

    var lignes = new List<string>();
    try {
      _wantPid = pi.dwProcessId;
      _found = IntPtr.Zero;
      int waited = 0;
      while (waited < timeoutMs) {
        Thread.Sleep(250); waited += 250;
        _found = IntPtr.Zero;
        EnumDesktopWindows(hDesk, Collect, IntPtr.Zero);
        if (_found != IntPtr.Zero) break;
      }
      if (_found == IntPtr.Zero)
        throw new Exception("aucune fenetre exploitable pour le pid " + pi.dwProcessId +
                            " apres " + (timeoutMs / 1000) + " s");

      Thread.Sleep(settleMs);

      // Le verdict se prend sur l'AMPLEUR du changement, jamais sur l'identite stricte des images.
      // Mesure du 19/07 sur deux temoins (un anime, un volontairement immobile) : l'immobile bouge
      // deja de 0 a 0,07 % de pixels (bruit de rendu, focus, sous-pixel), l'anime de 3,4 a 3,7 %.
      // Un premier jet comparait des EMPREINTES exactes : il a declare "MOUVEMENT PROUVE" sur le
      // temoin IMMOBILE (2 empreintes distinctes pour 0 % de pixels changes) -- une garde qui
      // validait precisement ce qu'elle devait refuser. Seul le controle negatif l'a revele.
      Bitmap reference = null;
      double bougeMax = 0;
      int vides = 0;

      try {
        for (int i = 0; i < frames; i++) {
          RECT r; GetWindowRect(_found, out r);
          int w = r.Right - r.Left, h = r.Bottom - r.Top;

          Bitmap bmp = Grab(_found, w, h, 2);
          if (Vide(bmp)) { bmp.Dispose(); bmp = Grab(_found, w, h, 0); }
          bool vide = Vide(bmp);
          if (vide) vides++;

          string chemin = Path.Combine(outDir, prefix + "-" + (i + 1).ToString("D3") + ".png");
          bmp.Save(chemin, ImageFormat.Png);

          if (reference == null) reference = (Bitmap)bmp.Clone();
          else {
            double pct = EcartPct(reference, bmp);
            if (pct > bougeMax) bougeMax = pct;
            bmp.Dispose();
          }

          lignes.Add("image " + (i + 1) + "/" + frames + " : " + w + "x" + h +
                     (vide ? "  [ATTENTION : quasi vide]" : "  [contenu present]") + "  -> " + chemin);

          if (i < frames - 1) Thread.Sleep(intervalMs);
        }
      } finally { if (reference != null) reference.Dispose(); }

      // VERDICT D'ANIMATION -- la garde qui empeche cette sequence d'etre verte a vide.
      // SEUIL 0,5 % : sept fois au-dessus du bruit mesure, sept fois sous le signal mesure.
      string amp = bougeMax.ToString("0.00") + " % de pixels changes au maximum";
      if (vides == frames)
        lignes.Add("VERDICT : ECHEC -- toutes les images sont quasi vides, rien n'a ete mesure.");
      else if (bougeMax < 0.5)
        lignes.Add("VERDICT : AUCUN MOUVEMENT SIGNIFICATIF (" + amp + ", seuil 0,50 %). " +
                   "Une sequence inerte ne prouve PAS une animation : soit l'animation ne tourne pas, " +
                   "soit la fenetre d'echantillonnage la manque (rallonger -Images / ajuster -IntervalMs). " +
                   "NE PAS presenter ceci comme un apercu anime valide.");
      else
        lignes.Add("VERDICT : MOUVEMENT PROUVE (" + amp + ", seuil 0,50 %). " +
                   "L'apercu montre effectivement quelque chose qui bouge.");

      return lignes.ToArray();
    } finally {
      try { TerminateProcess(pi.hProcess, 0); } catch {}
      CloseHandle(pi.hThread); CloseHandle(pi.hProcess);
      CloseDesktop(hDesk);
    }
  }

  /// Part des pixels echantillonnes qui changent VISIBLEMENT entre deux images (meme seuil
  /// perceptuel 24 que la garde Vide -- une seule notion de "different" dans tout le fichier).
  /// Rend 100 si les dimensions changent : une fenetre qui se redimensionne a bel et bien bouge.
  static double EcartPct(Bitmap a, Bitmap b) {
    if (a.Width != b.Width || a.Height != b.Height) return 100;
    int diff = 0, n = 0;
    for (int y = 0; y < a.Height; y += 11)
      for (int x = 0; x < a.Width; x += 11) {
        n++;
        Color p = a.GetPixel(x, y), q = b.GetPixel(x, y);
        if (Math.Abs(p.R - q.R) + Math.Abs(p.G - q.G) + Math.Abs(p.B - q.B) > 24) diff++;
      }
    return n == 0 ? 0 : (100.0 * diff / n);
  }

  static Bitmap Grab(IntPtr hwnd, int w, int h, uint flags) {
    var bmp = new Bitmap(w, h, PixelFormat.Format32bppArgb);
    using (var g = Graphics.FromImage(bmp)) {
      IntPtr hdc = g.GetHdc();
      try { PrintWindow(hwnd, hdc, flags); } finally { g.ReleaseHdc(hdc); }
    }
    return bmp;
  }

  /// Une capture est "vide" si presque tous les pixels echantillonnes sont identiques.
  /// Sert de GARDE : sans elle, un PNG tout noir passerait pour une verification reussie.
  static bool Vide(Bitmap b) {
    Color c0 = b.GetPixel(0, 0);
    int diff = 0, n = 0;
    for (int y = 0; y < b.Height; y += 7)
      for (int x = 0; x < b.Width; x += 7) {
        n++;
        Color c = b.GetPixel(x, y);
        if (Math.Abs(c.R - c0.R) + Math.Abs(c.G - c0.G) + Math.Abs(c.B - c0.B) > 24) diff++;
      }
    return n == 0 || (diff * 100 / n) < 2;
  }
}}
'@
}

# Le capteur se declare DPI-aware : sinon GetWindowRect rend des coordonnees virtualisees et on
# mesurerait une fenetre qui n'existe pas (une mesure fausse est pire qu'aucune mesure).
Add-Type -Namespace LSD -Name A -MemberDefinition '[DllImport("user32.dll")] public static extern bool SetProcessDPIAware();' -ErrorAction SilentlyContinue
try { [void][LSD.A]::SetProcessDPIAware() } catch {}

$g = [Drawing.Graphics]::FromHwnd([IntPtr]::Zero); $dpi = [int]$g.DpiX; $g.Dispose()
"DPI = $dpi  (echelle $([Math]::Round(100 * $dpi / 96)) %)  -- capture sur bureau INVISIBLE, rien ne s'affiche"
if ($Images -le 1) {
  # -------- mode historique : UNE image (comportement inchange) --------
  $res = [[noeud].SilentCap]::Capture($Exe, $Args, $Sortie, $TimeoutMs, $StabilisationMs)
  "Fenetre capturee : $res"
  "Ecrit : $Sortie"
}
else {
  # -------- mode SEQUENCE : N images + lecteur .html autonome --------
  $dossier = Split-Path -Parent $Sortie
  if (-not $dossier) { $dossier = "." }
  if (-not (Test-Path $dossier)) { New-Item -ItemType Directory -Path $dossier -Force | Out-Null }
  $prefixe = [IO.Path]::GetFileNameWithoutExtension($Sortie)

  # Les images d'un run PRECEDENT feraient un lecteur menteur (on croirait avoir capture ce qui
  # date d'avant). On nettoie AVANT, pour que ce qui sera lu plus bas vienne forcement de CE run.
  Get-ChildItem -Path $dossier -Filter "$prefixe-*.png" -ErrorAction SilentlyContinue |
    Remove-Item -Force -ErrorAction SilentlyContinue

  $lignes = [[noeud].SilentCap]::CaptureSeq($Exe, $Args, (Resolve-Path $dossier).Path, $prefixe,
                                       $TimeoutMs, $StabilisationMs, $Images, $IntervalMs)
  $lignes | ForEach-Object { $_ }

  $cadres = @(Get-ChildItem -Path $dossier -Filter "$prefixe-*.png" | Sort-Object Name)

  # GARDE DURE (bug reel tombe le 19/07 en ecrivant ce mode) : a la premiere version, le lecteur
  # .html s'ecrivait MEME quand la capture avait echoue -- les erreurs etaient non-terminantes et
  # l'execution continuait. On produisait donc un APERCU VIDE ayant l'apparence d'une preuve :
  # exactement la faute que ce mode existe pour empecher, reproduite par son propre outil.
  # Un apercu qui ne prouve rien ne doit PAS EXISTER : on echoue fort, on n'ecrit rien.
  if ($cadres.Count -eq 0) {
    throw "SEQUENCE ECHOUEE : aucune image produite -- aucun lecteur n'est ecrit. " +
          "Un apercu vide serait pire que pas d'apercu du tout."
  }

  $verdict = $lignes[-1]

  # Lecteur AUTONOME : images en base64 dans le .html, zero dependance, ouvrable d'un double-clic
  # (meme principe que la competence web-artifacts : un seul fichier, hors ligne).
  $b64 = $cadres | ForEach-Object {
    '"data:image/png;base64,' + [Convert]::ToBase64String([IO.File]::ReadAllBytes($_.FullName)) + '"'
  }
  $lecteur = Join-Path $dossier "$prefixe-apercu.html"

  $html = @"
<!doctype html><html lang="fr"><head><meta charset="utf-8">
<title>Apercu anime -- $prefixe</title>
<style>
 body{margin:0;background:#12171c;color:#dfe7ee;font:14px/1.5 Segoe UI,system-ui,sans-serif;
      display:flex;flex-direction:column;align-items:center;gap:14px;padding:22px}
 img{max-width:96vw;box-shadow:0 8px 30px #0009;border-radius:4px;display:block}
 .bar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;justify-content:center}
 button{background:#1d6f77;color:#fff;border:0;border-radius:4px;padding:7px 15px;cursor:pointer;font-size:14px}
 button:hover{background:#248490}
 .v{font-size:13px;opacity:.85;max-width:70ch;text-align:center}
 .k{font-variant-numeric:tabular-nums;opacity:.7}
</style></head><body>
<div class="bar">
  <button id="pp">Pause</button>
  <button id="pr">&#8249; precedente</button>
  <button id="su">suivante &#8250;</button>
  <span class="k" id="k"></span>
  <label class="k">vitesse <input id="sp" type="range" min="60" max="900" value="$IntervalMs"></label>
</div>
<img id="f" alt="apercu anime">
<div class="v">$verdict</div>
<script>
 const F=[$($b64 -join ',')]; let i=0,on=true,ms=$IntervalMs,t=null;
 const im=document.getElementById('f'),k=document.getElementById('k');
 function draw(){im.src=F[i];k.textContent=(i+1)+' / '+F.length;}
 function tick(){if(on){i=(i+1)%F.length;draw();}}
 function arm(){if(t)clearInterval(t);t=setInterval(tick,ms);}
 document.getElementById('pp').onclick=e=>{on=!on;e.target.textContent=on?'Pause':'Lecture';};
 document.getElementById('su').onclick=()=>{on=false;i=(i+1)%F.length;draw();};
 document.getElementById('pr').onclick=()=>{on=false;i=(i-1+F.length)%F.length;draw();};
 document.getElementById('sp').oninput=e=>{ms=+e.target.value;arm();};
 draw();arm();
</script></body></html>
"@
  [IO.File]::WriteAllText($lecteur, $html, [Text.Encoding]::UTF8)

  ""
  "Lecteur autonome ecrit : $lecteur"
  "  -> a OUVRIR devant l'humain : c'est lui qui montre le mouvement. Les .png seuls ne le prouvent pas."
}
