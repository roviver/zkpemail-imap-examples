param(
    [string]$HostName = "mail.zkpemail.com",
    [int]$Port = 993
)

$client = [System.Net.Sockets.TcpClient]::new()
try {
    $client.Connect($HostName, $Port)
    $ssl = [System.Net.Security.SslStream]::new($client.GetStream(), $false)
    $ssl.AuthenticateAsClient($HostName)
    Write-Host "OK: TLS established with $HostName:$Port"
    Write-Host "Protocol: $($ssl.SslProtocol)"
    Write-Host "Certificate subject: $($ssl.RemoteCertificate.Subject)"
} finally {
    if ($ssl) { $ssl.Dispose() }
    $client.Dispose()
}
