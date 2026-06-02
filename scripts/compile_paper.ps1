$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$MainTex = Join-Path $Root "main.tex"
$BuildDir = Join-Path $Root "build"
$CompileScript = "C:\Users\Owl\.codex\plugins\cache\openai-bundled\latex\0.2.2\scripts\compile_latex.py"
$Python = "C:\Users\Owl\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
$Pdf = Join-Path $BuildDir "main.pdf"

New-Item -ItemType Directory -Force -Path $BuildDir | Out-Null

& $Python $CompileScript $MainTex --compiler tectonic --output-directory $BuildDir

if ($LASTEXITCODE -ne 0 -or -not (Test-Path $Pdf)) {
    throw "Paper compilation did not create $Pdf"
}
