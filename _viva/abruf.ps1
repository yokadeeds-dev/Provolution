# abruf.ps1 - taeglicher Abruf von Nachrichtenquellen fuer eine persoenliche Tagesausgabe. Im Netz nur lesend.
# Persoenliches Werkzeug des Autors: kein Teil des Rahmenwerks Provolution, keine Daten, keine Belege.
# Die Laufdaten (Ordner zustand) bleiben lokal und stehen in .gitignore.
# Diese Datei bleibt reines ASCII: Windows PowerShell 5.1 liest Umlaute in Skripten sonst falsch.
#
# Der taegliche Lauf braucht nur zwei feste Befehle (so bleiben die Freigaben eng):
#   abruf.ps1                         Abruf: alle Quellen aus quellen.json, Ergebnis in zustand\abruf.txt
#                                     (nur Neues seit dem letzten festgeschriebenen Lauf). Jeder Link wird dabei
#                                     geoeffnet; was nicht mit 200 antwortet, traegt den Vermerk LINK.
#                                     Der Text jeder Meldung liegt danach unter zustand\texte\<Nummer>.txt
#                                     (fuer Zweifel und Stichprobe; nicht bei Audio).
#   abruf.ps1 -Abschluss              schreibt den Zustand fest. Im Probelauf (zustand\probelauf.flag) ohne Wirkung.
# Nur fuer die Arbeit von Hand:
#   abruf.ps1 -OhneTexte              Abruf wie oben, Links nur anklopfen, keine Texte holen
#   abruf.ps1 -Pruefe -Nummern 3,8    prueft die Links der genannten Meldungen noch einmal
#   abruf.ps1 -Text -Nummern 3        gibt den lesbaren Text der Seite aus
# Das Skript ruft nur die Quellen aus quellen.json und Links aus deren Meldungen auf, keine frei waehlbaren Adressen.
param(
  [switch]$Pruefe,
  [switch]$Text,
  [switch]$Abschluss,
  [switch]$OhneTexte,
  [int[]]$Nummern = @(),
  [int]$ErsteStunden = 30,
  [int]$MaxStunden = 72,
  [int]$MaxJeQuelle = 60,
  [int]$AnreisserLen = 260,
  [int]$TextLen = 3500
)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Add-Type -AssemblyName System.Net.Http

$utf8 = New-Object System.Text.UTF8Encoding($false)
$inv = [System.Globalization.CultureInfo]::InvariantCulture
$de = [System.Globalization.CultureInfo]::GetCultureInfo('de-DE')
$root = $PSScriptRoot
$zst = Join-Path $root 'zustand'
if (-not (Test-Path -LiteralPath $zst)) { New-Item -ItemType Directory -Path $zst | Out-Null }
$fGesehen = Join-Path $zst 'gesehen.txt'
$fLetzter = Join-Path $zst 'letzter_lauf.txt'
$fOffen = Join-Path $zst 'offen.txt'
$fAbruf = Join-Path $zst 'abruf.txt'
$fNummern = Join-Path $zst 'abruf_links.txt'
$fProbe = Join-Path $zst 'probelauf.flag'
$fLog = Join-Path $zst 'lauf.log'

$handler = New-Object System.Net.Http.HttpClientHandler
$handler.AutomaticDecompression = [System.Net.DecompressionMethods]::GZip -bor [System.Net.DecompressionMethods]::Deflate
$http = New-Object System.Net.Http.HttpClient($handler)
$http.Timeout = [TimeSpan]::FromSeconds(20)
$http.DefaultRequestHeaders.UserAgent.ParseAdd('Mozilla/5.0 (compatible; feed-reader)')

function Get-Fehlertext($err) {
  $x = $err.Exception
  while ($x.InnerException) { $x = $x.InnerException }
  $m = [string]$x.Message
  if ($x -is [System.Threading.Tasks.TaskCanceledException]) { $m = 'Zeitueberschreitung' }
  return (($m -replace '\s+', ' ').Trim())
}

function Get-Seite([string]$url) {
  $resp = $script:http.GetAsync($url).GetAwaiter().GetResult()
  $code = [int]$resp.StatusCode
  $bytes = $resp.Content.ReadAsByteArrayAsync().GetAwaiter().GetResult()
  $enc = [System.Text.Encoding]::UTF8
  if ($bytes.Length -gt 0) {
    $kopf = [System.Text.Encoding]::ASCII.GetString($bytes, 0, [Math]::Min(300, $bytes.Length))
    $m = [regex]::Match($kopf, '<\?xml[^>]*encoding=["'']([A-Za-z0-9_\-]+)["'']')
    if ($m.Success) { try { $enc = [System.Text.Encoding]::GetEncoding($m.Groups[1].Value) } catch { $enc = [System.Text.Encoding]::UTF8 } }
  }
  $ziel = [string]$resp.RequestMessage.RequestUri
  return [pscustomobject]@{ code = $code; text = $enc.GetString($bytes); ziel = $ziel }
}

function Convert-Rein([string]$s) {
  if (-not $s) { return '' }
  $s = $s -replace '<!\[CDATA\[', '' -replace '\]\]>', ''
  $s = [System.Net.WebUtility]::HtmlDecode($s)
  $s = $s -replace '(?s)<[^>]+>', ' '
  $s = [System.Net.WebUtility]::HtmlDecode($s)
  return (($s -replace '\s+', ' ').Trim())
}

function Get-Feld([string]$block, [string[]]$tags) {
  foreach ($t in $tags) {
    $m = [regex]::Match($block, "(?s)<$t(\s[^>]*)?>(.*?)</$t>")
    if ($m.Success) { return (Convert-Rein $m.Groups[2].Value) }
  }
  return ''
}

function Get-Meta([string]$html, [string]$name) {
  $n = [regex]::Escape($name)
  $m = [regex]::Match($html, '(?is)<meta[^>]+(?:property|name)="' + $n + '"[^>]*content="([^"]*)"')
  if (-not $m.Success) { $m = [regex]::Match($html, '(?is)<meta[^>]+content="([^"]*)"[^>]*(?:property|name)="' + $n + '"') }
  if ($m.Success) { return (Convert-Rein $m.Groups[1].Value) }
  return ''
}

function Convert-Datum([string]$s) {
  if (-not $s) { return $null }
  $s = $s.Trim()
  $dto = [DateTimeOffset]::MinValue
  $stil = [System.Globalization.DateTimeStyles]::AssumeLocal
  if ([DateTimeOffset]::TryParse($s, $script:inv, $stil, [ref]$dto)) { return $dto.LocalDateTime }
  $t = $s -replace '\s+[A-Za-z]{2,5}$', ''
  if ([DateTimeOffset]::TryParse($t, $script:inv, $stil, [ref]$dto)) { return $dto.LocalDateTime }
  return $null
}

# Seitentext: erst die Tags entfernen, dann die Zeichenkuerzel aufloesen. Andersherum laufen
# eingebettete Daten aus Attributen (zum Beispiel Player-Angaben) in den Text.
function Convert-Seitentext([string]$h) {
  $t = $h -replace '(?is)<script.*?</script>', ' ' -replace '(?is)<style.*?</style>', ' ' -replace '(?is)<noscript.*?</noscript>', ' ' -replace '(?s)<!--.*?-->', ' '
  $t = $t -replace '(?is)<(nav|header|footer|aside|form|figure|svg|button)[\s>].*?</\1>', ' '
  $t = $t -replace '(?s)<[^>]+>', ' '
  $t = [System.Net.WebUtility]::HtmlDecode($t)
  return (($t -replace '\s+', ' ').Trim())
}

# Nimmt den laengsten article-Block. Ist der zu kurz (Seite mit Anreissern), den main-Block, sonst die ganze Seite.
function Get-Lesetext([string]$html, [int]$len) {
  $best = ''
  foreach ($m in [regex]::Matches($html, '(?is)<article[\s>].*?</article>')) {
    $c = Convert-Seitentext $m.Value
    if ($c.Length -gt $best.Length) { $best = $c }
  }
  if ($best.Length -lt 600) {
    $mm = [regex]::Match($html, '(?is)<main[\s>].*</main>')
    if ($mm.Success) { $c = Convert-Seitentext $mm.Value; if ($c.Length -gt $best.Length) { $best = $c } }
  }
  if ($best.Length -lt 600) {
    $c = Convert-Seitentext $html
    if ($c.Length -gt $best.Length) { $best = $c }
  }
  if ($best.Length -gt $len) { $best = $best.Substring(0, $len) + ' [gekuerzt]' }
  return $best
}

# ---------------------------------------------------------------- Abschluss
if ($Abschluss) {
  if (Test-Path -LiteralPath $fProbe) {
    [System.IO.File]::AppendAllText($fLog, ((Get-Date).ToString('yyyy-MM-dd HH:mm') + " | Abschluss | Probelauf, nichts festgeschrieben`n"), $utf8)
    'PROBELAUF: Zustand nicht festgeschrieben.'
    return
  }
  if (-not (Test-Path -LiteralPath $fOffen)) { 'Kein offener Abruf. Nichts festzuschreiben.'; return }
  $z = [System.IO.File]::ReadAllLines($fOffen, $utf8)
  $start = $z[0]
  $tag = (Get-Date).ToString('yyyy-MM-dd')
  $grenze = (Get-Date).AddDays(-30).ToString('yyyy-MM-dd')
  $alle = New-Object System.Collections.Generic.List[string]
  if (Test-Path -LiteralPath $fGesehen) {
    foreach ($x in [System.IO.File]::ReadAllLines($fGesehen, $utf8)) {
      $p = $x.Split("`t")
      if ($p.Count -ge 2 -and [string]::CompareOrdinal($p[0], $grenze) -ge 0) { $alle.Add($x) }
    }
  }
  $n = 0
  for ($i = 1; $i -lt $z.Count; $i++) { if ($z[$i]) { $alle.Add($tag + "`t" + $z[$i]); $n++ } }
  [System.IO.File]::WriteAllLines($fGesehen, $alle.ToArray(), $utf8)
  [System.IO.File]::WriteAllText($fLetzter, $start, $utf8)
  Remove-Item -LiteralPath $fOffen
  [System.IO.File]::AppendAllText($fLog, ((Get-Date).ToString('yyyy-MM-dd HH:mm') + ' | Abschluss | ' + $n + " Links festgeschrieben`n"), $utf8)
  ('Abschluss: ' + $n + ' Links festgeschrieben. Naechstes Fenster beginnt bei ' + $start)
  return
}

# ---------------------------------------------------------------- Links pruefen, Text lesen
if ($Pruefe -or $Text) {
  $ziele = New-Object System.Collections.ArrayList
  if ($Nummern.Count -gt 0) {
    $map = @{}
    if (Test-Path -LiteralPath $fNummern) {
      foreach ($x in [System.IO.File]::ReadAllLines($fNummern, $utf8)) { $p = $x.Split("`t"); if ($p.Count -ge 2) { $map[[int]$p[0]] = $p[1] } }
    }
    foreach ($n in $Nummern) {
      if ($map.ContainsKey($n)) { [void]$ziele.Add([pscustomobject]@{ nr = [string]$n; url = [string]$map[$n] }) }
      else { ('' + $n + ' | unbekannte Nummer') }
    }
  }
  foreach ($z in $ziele) {
    try {
      if ($Text) {
        $s = Get-Seite $z.url
        ('== ' + $z.nr + ' | ' + $s.code + ' | ' + $z.url)
        $ti = Get-Meta $s.text 'og:title'
        if (-not $ti) { $tm = [regex]::Match($s.text, '(?is)<title[^>]*>(.*?)</title>'); if ($tm.Success) { $ti = Convert-Rein $tm.Groups[1].Value } }
        ('TITEL: ' + $ti)
        ('TEXT: ' + (Get-Lesetext $s.text $TextLen))
      }
      else {
        $resp = $http.GetAsync($z.url, [System.Net.Http.HttpCompletionOption]::ResponseHeadersRead).GetAwaiter().GetResult()
        $code = [int]$resp.StatusCode
        $ziel = [string]$resp.RequestMessage.RequestUri
        $resp.Dispose()
        $zus = ''
        if ($ziel -ne $z.url) { $zus = ' | weitergeleitet nach ' + $ziel }
        ('' + $z.nr + ' | ' + $code + ' | ' + $z.url + $zus)
      }
    }
    catch { ('' + $z.nr + ' | FEHLER | ' + $z.url + ' | ' + (Get-Fehlertext $_)) }
  }
  return
}

# ---------------------------------------------------------------- Abruf
$jetzt = Get-Date
$erste = $true
$seit = $jetzt.AddHours(-$ErsteStunden)
if (Test-Path -LiteralPath $fLetzter) {
  $l = Convert-Datum ([System.IO.File]::ReadAllText($fLetzter, $utf8))
  if ($l) {
    $erste = $false
    $seit = $l
    $grenze = $jetzt.AddHours(-$MaxStunden)
    if ($seit -lt $grenze) { $seit = $grenze }
  }
}
$tol = $seit.AddHours(-3)

$gesehen = @{}
if (Test-Path -LiteralPath $fGesehen) {
  foreach ($x in [System.IO.File]::ReadAllLines($fGesehen, $utf8)) { $p = $x.Split("`t"); if ($p.Count -ge 2) { $gesehen[$p[1]] = $p[0] } }
}

$roh = New-Object System.Collections.ArrayList
$nebenlinks = New-Object System.Collections.ArrayList
$hoeren = 'H' + [char]0xF6 + 'ren'

function Add-Roh($q, [string]$titel, [string]$link, [string]$datum, [string]$anreisser, [string]$zusatz) {
  if (-not $link) { return }
  [void]$script:roh.Add([pscustomobject]@{
      kurz = [string]$q.kurz; quelle = [string]$q.name; bereich = [string]$q.bereich; hinweis = [string]$q.hinweis
      titel = $titel; link = $link.Trim(); datum = (Convert-Datum $datum); anreisser = $anreisser; zusatz = $zusatz
      status = ''; lesetext = ''
    })
}

# Oeffnet jeden Link (vier gleichzeitig). Ohne Text nur die Kopfzeilen, mit Text die ganze Seite.
function Test-Links($liste, [bool]$mitText) {
  $i = 0
  while ($i -lt $liste.Count) {
    $teil = New-Object System.Collections.ArrayList
    $voll = New-Object System.Collections.ArrayList
    $tasks = New-Object 'System.Collections.Generic.List[System.Threading.Tasks.Task]'
    while ($teil.Count -lt 4 -and $i -lt $liste.Count) {
      $e = $liste[$i]
      $i++
      $holeText = $mitText -and ($e.kurz -notlike 'wdr5_*') -and (-not $e.lesetext)
      if ($e.status -and -not $holeText) { continue }
      try {
        if ($holeText) { $t = $script:http.GetAsync([string]$e.link) }
        else { $t = $script:http.GetAsync([string]$e.link, [System.Net.Http.HttpCompletionOption]::ResponseHeadersRead) }
        [void]$teil.Add($e)
        [void]$voll.Add($holeText)
        $tasks.Add($t)
      }
      catch { $e.status = 'Fehler' }
    }
    if ($tasks.Count -eq 0) { continue }
    try { [void][System.Threading.Tasks.Task]::WaitAll($tasks.ToArray(), 45000) } catch { $null = $_ }
    for ($k = 0; $k -lt $teil.Count; $k++) {
      $t = $tasks[$k]
      $e = $teil[$k]
      if ($t.Status -eq [System.Threading.Tasks.TaskStatus]::RanToCompletion) {
        $e.status = [string][int]$t.Result.StatusCode
        if ($voll[$k] -and $e.status -eq '200') {
          try {
            $bytes = $t.Result.Content.ReadAsByteArrayAsync().GetAwaiter().GetResult()
            $e.lesetext = Get-Lesetext ([System.Text.Encoding]::UTF8.GetString($bytes)) $script:TextLen
          }
          catch { $e.lesetext = '' }
        }
        $t.Result.Dispose()
      }
      elseif ($t.IsCanceled) { $e.status = 'Zeit' }
      else { $e.status = 'Fehler' }
    }
  }
}

function Read-Feed($q) {
  $r = Get-Seite $q.url
  if ($r.code -ne 200) { throw ('HTTP ' + $r.code) }
  $ms = [regex]::Matches($r.text, '(?s)<(item|entry)[\s>].*?</\1>')
  foreach ($m in $ms) {
    $b = $m.Value
    $titel = Get-Feld $b @('title')
    $link = Get-Feld $b @('link')
    if (-not $link) {
      $lm = [regex]::Match($b, '<link[^>]*href="([^"]+)"')
      if ($lm.Success) { $link = [System.Net.WebUtility]::HtmlDecode($lm.Groups[1].Value) }
    }
    $datum = Get-Feld $b @('pubDate', 'dc:date', 'updated', 'published')
    $anr = Get-Feld $b @('description', 'summary', 'content:encoded', 'content')
    Add-Roh $q $titel $link $datum $anr ''
  }
  return $ms.Count
}

function Read-Squirrel($q) {
  $r = Get-Seite $q.url
  if ($r.code -ne 200) { throw ('HTTP ' + $r.code) }
  $ms = [regex]::Matches($r.text, '(?s)<item[\s>].*?</item>')
  foreach ($m in $ms) {
    $b = $m.Value
    $titel = Get-Feld $b @('title')
    $link = (Get-Feld $b @('link')).Trim()
    $datum = Get-Feld $b @('pubDate')
    $anr = Get-Feld $b @('description')
    if (-not $link) { continue }
    if ($script:gesehen.ContainsKey($link)) { continue }
    $d = Convert-Datum $datum
    if ($d -and $d -lt $script:tol) { continue }
    $einzel = 0
    try {
      $p = Get-Seite $link
      $teile = [regex]::Split($p.text, 'class="wp-block-group teaser-box"')
      for ($i = 1; $i -lt $teile.Count; $i++) {
        $t = $teile[$i]
        $lm = [regex]::Match($t, '<a\s+href="(https?://[^"]+)"')
        if (-not $lm.Success) { continue }
        $orig = [System.Net.WebUtility]::HtmlDecode($lm.Groups[1].Value)
        $am = [regex]::Match($t, '(?s)<img[^>]*class="news-teaser-img"[^>]*alt="([^"]*)"')
        if (-not $am.Success) { $am = [regex]::Match($t, '(?s)<img[^>]*alt="([^"]*)"[^>]*class="news-teaser-img"') }
        $tt = ''
        if ($am.Success) { $tt = Convert-Rein $am.Groups[1].Value }
        $lang = ''
        foreach ($x in [regex]::Matches($t, '(?s)<a[^>]*color:\s*inherit[^>]*>(.*?)</a>')) {
          $c = Convert-Rein $x.Groups[1].Value
          if ($c.Length -gt $lang.Length) { $lang = $c }
        }
        $qn = ''
        $qm = [regex]::Match($t, '>\s*Quelle:\s*([^<]+)<')
        if ($qm.Success) { $qn = Convert-Rein $qm.Groups[1].Value }
        if (-not $tt) { $tt = $lang; if ($tt.Length -gt 110) { $tt = $tt.Substring(0, 110) } }
        Add-Roh $q $tt $orig $datum $lang ('Original bei: ' + $qn)
        $einzel++
      }
    }
    catch { $einzel = 0 }
    if ($einzel -eq 0) { Add-Roh $q $titel $link $datum $anr 'ganze Ausgabe, Einzelmeldungen nicht lesbar' }
    else { [void]$script:nebenlinks.Add($link) }
  }
  return $ms.Count
}

function Read-Lippewelle($q) {
  $r = Get-Seite $q.url
  if ($r.code -ne 200) { throw ('HTTP ' + $r.code) }
  $ms = [regex]::Matches($r.text, 'href="((?:https://www\.lippewelle\.de)?/artikel/[^"#?]+)"')
  $eigen = @{}
  $geholt = 0
  foreach ($m in $ms) {
    $h = $m.Groups[1].Value
    if ($h.StartsWith('/')) { $h = 'https://www.lippewelle.de' + $h }
    if ($eigen.ContainsKey($h)) { continue }
    $eigen[$h] = 1
    if ($script:gesehen.ContainsKey($h)) { continue }
    if ($geholt -ge 12) { continue }
    $geholt++
    $titel = ''; $anr = ''; $datum = ''; $code = ''; $lese = ''
    try {
      $p = Get-Seite $h
      $code = [string]$p.code
      $lese = Get-Lesetext $p.text $script:TextLen
      $titel = Get-Meta $p.text 'og:title'
      $anr = Get-Meta $p.text 'og:description'
      $datum = Get-Meta $p.text 'article:published_time'
      if (-not $datum) {
        $dm = [regex]::Match($p.text, '"datePublished"\s*:\s*"([^"]+)"')
        if ($dm.Success) { $datum = $dm.Groups[1].Value }
      }
    }
    catch { $titel = '' }
    if (-not $titel) { $titel = ((($h -replace '^.*/artikel/', '') -replace '-\d+$', '') -replace '-', ' ') }
    Add-Roh $q $titel $h $datum $anr ''
    $letzter = $script:roh[$script:roh.Count - 1]
    $letzter.status = $code
    $letzter.lesetext = $lese
    [void]$script:nebenlinks.Add($h)
  }
  return $eigen.Count
}

function Read-Audiothek($q) {
  $r = Get-Seite ('https://api.ardaudiothek.de/programsets/' + $q.id + '?order=desc&offset=0&limit=12')
  if ($r.code -ne 200) { throw ('HTTP ' + $r.code) }
  $j = $r.text | ConvertFrom-Json
  $items = @($j.data.programSet.items.nodes)
  foreach ($it in $items) {
    $datum = [string]$it.publicationStartDateAndTime
    if (-not $datum) { $datum = [string]$it.publishDate }
    $min = ''
    if ($it.duration) { $min = $script:hoeren + ' ' + [string][Math]::Round([double]$it.duration / 60) + ' Min' }
    $link = [string]$it.sharingUrl
    if (-not $link -and $it.id) { $link = 'https://www.ardaudiothek.de/episode/' + $it.id + '/' }
    Add-Roh $q ([string]$it.title) $link $datum (Convert-Rein ([string]$it.synopsis)) $min
  }
  return $items.Count
}

function Read-Nina([string]$ars) {
  $r = Get-Seite ('https://warnung.bund.de/api31/dashboard/' + $ars + '.json')
  if ($r.code -ne 200) { throw ('HTTP ' + $r.code) }
  $t = $r.text.Trim()
  $out = New-Object System.Collections.Generic.List[string]
  if (-not $t -or $t -eq '[]') { return $out }
  $j = $t | ConvertFrom-Json
  foreach ($w in @($j)) {
    $kopf = [string]$w.i18nTitle.de
    if (-not $kopf) { $kopf = [string]$w.payload.data.headline }
    $out.Add('- ' + $kopf + ' | Stufe: ' + [string]$w.payload.data.severity + ' | von: ' + [string]$w.payload.data.provider + ' | gesendet: ' + [string]$w.sent)
  }
  return $out
}

$cfg = [System.IO.File]::ReadAllText((Join-Path $root 'quellen.json'), $utf8) | ConvertFrom-Json
$stand = New-Object System.Collections.ArrayList
foreach ($q in @($cfg.quellen)) {
  try {
    $art = [string]$q.art
    if ($art -eq 'squirrel') { $n = Read-Squirrel $q }
    elseif ($art -eq 'lippewelle') { $n = Read-Lippewelle $q }
    elseif ($art -eq 'audiothek') { $n = Read-Audiothek $q }
    else { $n = Read-Feed $q }
    [void]$stand.Add([pscustomobject]@{ kurz = [string]$q.kurz; name = [string]$q.name; ok = $true; anzahl = [string]$n; fehler = '' })
  }
  catch {
    [void]$stand.Add([pscustomobject]@{ kurz = [string]$q.kurz; name = [string]$q.name; ok = $false; anzahl = '0'; fehler = (Get-Fehlertext $_) })
  }
}

$warn = New-Object System.Collections.Generic.List[string]
$warnFehler = ''
try { foreach ($w in @(Read-Nina ([string]$cfg.nina_ars))) { if ($w) { $warn.Add([string]$w) } } }
catch { $warnFehler = Get-Fehlertext $_ }

# Nur Neues: nicht gesehen, nicht doppelt, nicht aelter als das Fenster (mit 3 Stunden Spielraum)
$neu = New-Object System.Collections.ArrayList
$schon = @{}
$jeQuelle = @{}
foreach ($e in $roh) {
  if ($gesehen.ContainsKey($e.link)) { continue }
  if ($schon.ContainsKey($e.link)) { continue }
  if ($e.datum -and $e.datum -lt $tol) { continue }
  $k = $e.kurz
  if (-not $jeQuelle.ContainsKey($k)) { $jeQuelle[$k] = 0 }
  if ($jeQuelle[$k] -ge $MaxJeQuelle) { continue }
  $jeQuelle[$k]++
  $schon[$e.link] = 1
  [void]$neu.Add($e)
}

$istProbe = Test-Path -LiteralPath $fProbe

# Jeden Link oeffnen und den Text holen (fuer Zweifel und Stichprobe).
$mitText = -not [bool]$OhneTexte
[Net.ServicePointManager]::DefaultConnectionLimit = 6
$uhr = [System.Diagnostics.Stopwatch]::StartNew()
Test-Links $neu $mitText
$uhr.Stop()
$dTexte = Join-Path $zst 'texte'
if (-not (Test-Path -LiteralPath $dTexte)) { New-Item -ItemType Directory -Path $dTexte | Out-Null }
Get-ChildItem -LiteralPath $dTexte -Filter '*.txt' -File | Remove-Item -Force
$linkFehler = @($neu | Where-Object { $_.status -ne '200' }).Count

$gestern = $jetzt.AddDays(-1)
$kal = 'Werktag'
if ($jetzt.DayOfWeek -eq [DayOfWeek]::Saturday -or $jetzt.DayOfWeek -eq [DayOfWeek]::Sunday) { $kal = 'Wochenende' }
$ausfall = @($stand | Where-Object { -not $_.ok }).Count

$sb = New-Object System.Text.StringBuilder
$jn = @{ $true = 'ja'; $false = 'nein' }
[void]$sb.AppendLine('ABRUF ' + $jetzt.ToString('yyyy-MM-dd HH:mm') + ' | Fenster seit ' + $seit.ToString('yyyy-MM-dd HH:mm') + ' | ERSTE AUSGABE: ' + $jn[$erste] + ' | PROBELAUF: ' + $jn[$istProbe])
[void]$sb.AppendLine('HEUTE: ' + $jetzt.ToString('dddd, d.M.yyyy', $de) + ' | GESTERN: ' + $gestern.ToString('dddd, d.M.yyyy', $de) + ' | KALENDER: ' + $kal)
[void]$sb.AppendLine('QUELLEN: ' + $stand.Count + ', davon ausgefallen: ' + $ausfall)
foreach ($s in $stand) {
  $nq = 0
  if ($jeQuelle.ContainsKey($s.kurz)) { $nq = $jeQuelle[$s.kurz] }
  if ($s.ok) { [void]$sb.AppendLine('  ok     ' + $s.kurz + ' | ' + $s.name + ' | gelesen ' + $s.anzahl + ' | neu ' + $nq) }
  else { [void]$sb.AppendLine('  FEHLER ' + $s.kurz + ' | ' + $s.name + ' | ' + $s.fehler) }
}
if ($warnFehler) { [void]$sb.AppendLine('AMTLICHE WARNUNGEN (NINA, Stadt Hamm): nicht abrufbar (' + $warnFehler + ')') }
elseif ($warn.Count -eq 0) { [void]$sb.AppendLine('AMTLICHE WARNUNGEN (NINA, Stadt Hamm): keine aktive Meldung') }
else {
  [void]$sb.AppendLine('AMTLICHE WARNUNGEN (NINA, Stadt Hamm): ' + $warn.Count + ' | Einzelheiten: https://warnung.bund.de/meldungen')
  foreach ($w in $warn) { [void]$sb.AppendLine('  ' + $w) }
}
[void]$sb.AppendLine('NEUE MELDUNGEN: ' + $neu.Count + ' | Links nicht erreichbar: ' + $linkFehler + ' (Vermerk LINK an der Meldung)')
if ($mitText) { [void]$sb.AppendLine('TEXTE: je Meldung unter zustand\texte\<Nummer>.txt (nicht bei Audio, nicht bei Vermerk LINK)') }
else { [void]$sb.AppendLine('TEXTE: keine') }
$kopf = $sb.ToString()
[void]$sb.AppendLine('----')

# Achtung: Variablennamen sind in PowerShell nicht von Gross- und Kleinschreibung abhaengig.
# Diese Liste darf deshalb nicht wie der Parameter -Nummern heissen.
$nrZeilen = New-Object System.Collections.Generic.List[string]
$offen = New-Object System.Collections.Generic.List[string]
$offen.Add($jetzt.ToString('o'))
$nr = 0
foreach ($e in $neu) {
  $nr++
  $d = 'ohne Datum'
  if ($e.datum) { $d = $e.datum.ToString('dd.MM. HH:mm') }
  $z = '[' + $nr + '] ' + $e.quelle + ' | ' + $e.bereich + ' | ' + $d
  if ($e.zusatz) { $z += ' | ' + $e.zusatz }
  if ($e.hinweis) { $z += ' | ' + $e.hinweis }
  if ($e.status -ne '200') { $z += ' | LINK ' + $e.status }
  if ($mitText -and $e.lesetext) { [System.IO.File]::WriteAllText((Join-Path $dTexte ('' + $nr + '.txt')), ($e.titel + "`n" + $e.link + "`n`n" + $e.lesetext + "`n"), $utf8) }
  $a = [string]$e.anreisser
  if ($a.Length -gt $AnreisserLen) { $a = $a.Substring(0, $AnreisserLen) + ' ...' }
  [void]$sb.AppendLine($z)
  [void]$sb.AppendLine('T: ' + $e.titel)
  if ($a -and $a -ne $e.titel) { [void]$sb.AppendLine('A: ' + $a) }
  [void]$sb.AppendLine('L: ' + $e.link)
  $nrZeilen.Add('' + $nr + "`t" + $e.link)
  $offen.Add($e.link)
}
foreach ($l in $nebenlinks) { $offen.Add([string]$l) }
[void]$sb.AppendLine('ENDE')

[System.IO.File]::WriteAllText($fAbruf, ($sb.ToString() -replace "`r`n", "`n"), $utf8)
[System.IO.File]::WriteAllLines($fNummern, $nrZeilen.ToArray(), $utf8)
[System.IO.File]::WriteAllLines($fOffen, $offen.ToArray(), $utf8)
[System.IO.File]::AppendAllText($fLog, ($jetzt.ToString('yyyy-MM-dd HH:mm') + ' | Abruf | ' + $neu.Count + ' neu | Ausfall ' + $ausfall + ' | Links nicht erreichbar ' + $linkFehler + ' | Linkpruefung ' + [int]$uhr.Elapsed.TotalSeconds + ' s | Probelauf ' + $jn[$istProbe] + "`n"), $utf8)

$kopf.TrimEnd()
('Datei: ' + $fAbruf)
