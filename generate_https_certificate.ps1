$cert = New-SelfSignedCertificate -DnsName "localhost" -CertStoreLocation "cert:\LocalMachine\My" -KeyLength 2048 -KeyAlgorithm RSA -KeyUsage DigitalSignature,KeyEncipherment -Type SSLServerAuthentication
$thumbprint = $cert.Thumbprint
Export-Certificate -Cert $cert -FilePath cert.pem