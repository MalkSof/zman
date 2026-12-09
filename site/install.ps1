# Tu Hora Vale: instala la app para Windows, o la actualiza si ya estaba.
#
#   {{command}}
#
# Baja el instalador de la versión {{version}} desde GitHub, comprueba que sea
# el archivo publicado y lo ejecuta. No pide permisos de administrador.
# El código de la app y de este archivo: {{repo}}

& {
    $ErrorActionPreference = 'Stop'
    $version = '{{version}}'
    $url = '{{installer}}'
    $sha256 = '{{sha256}}'
    $file = Join-Path ([IO.Path]::GetTempPath()) "TuHoraVale_${version}_x64-setup.exe"

    try {
        if (-not [Environment]::Is64BitOperatingSystem) {
            throw 'Tu Hora Vale necesita Windows de 64 bits.'
        }
        # GitHub exige TLS 1.2, que Windows PowerShell 5 no siempre ofrece solo.
        [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

        Write-Host "Bajando Tu Hora Vale $version..."
        # Sin la barra de avance, que en Windows PowerShell 5 frena la descarga.
        $ProgressPreference = 'SilentlyContinue'
        Invoke-WebRequest -Uri $url -OutFile $file -UseBasicParsing

        if ((Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash -ne $sha256) {
            throw 'El archivo que se bajó no es el instalador publicado. No se instaló nada.'
        }

        Write-Host 'Instalando...'
        # /P: el instalador muestra el avance y no pregunta nada.
        $installer = Start-Process -FilePath $file -ArgumentList '/P' -PassThru
        # Sin pedirlo ahora, Windows PowerShell 5 no llega a leer el código de salida.
        $null = $installer.Handle
        $installer.WaitForExit()
        if ($installer.ExitCode -ne 0) {
            throw "El instalador terminó con el código $($installer.ExitCode)."
        }

        # Donde el instalador anota la carpeta en la que dejó la app.
        $folder = (Get-ItemProperty 'HKCU:\Software\MalkaDigital\Tu Hora Vale').'(default)'
        $app = Join-Path $folder 'tuhoravale.exe'
        if (-not (Test-Path -LiteralPath $app)) {
            throw 'El instalador terminó, pero la app no quedó instalada.'
        }
        Start-Process -FilePath $app

        Write-Host 'Listo: Tu Hora Vale quedó instalada y abierta.' -ForegroundColor Green
        Write-Host 'Vive al lado del reloj y ya está registrando.'
    } catch {
        Write-Host "No se pudo instalar: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host 'Podés bajar el instalador a mano desde {{site}}descargar/'
    } finally {
        Remove-Item -LiteralPath $file -ErrorAction SilentlyContinue
    }
}
