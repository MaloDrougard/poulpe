

# Fake Arduino on the laptop
it create a fake serial port. every thing recieved on ttyFAKE0 is simply outputed on ttFAKE1

$ socat -d -d pty,raw,echo=0,link=/tmp/ttyFAKE0 pty,raw,echo=0,link=/tmp/ttyFAKE1



## systemd poulpe services

Le fichier `poulpe-*.service` permet de lancer les applications `picam.py`, `arduino-api.py`, `midi.py` au démarrage.

Installation:

```bash
sudo cp ./poulpe-*.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl restart poulpe-*
sudo systemctl status poulpe-*.service
```

Vérification:

```bash
systemctl status poulpe-*.service
journalctl -u poulpe-*.service -f