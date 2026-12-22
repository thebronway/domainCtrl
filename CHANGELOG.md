# domainCtrl Changelog

*Last updated: 2026-12-21*  
*Current Version: v0.6.8*

## Overview
This document tracks past changes starting with v0.6.5

## Changelog

### Release v0.6.8
- Fixed: creating a certificate for a newly added domain no longer errors on the first click
- Fixed: forcing a DDNS update for a newly added domain no longer errors on the first click
- Certificate, DDNS and Route 53 actions are now logged with the domain name, so they appear in the domain's log view
- Added `docker-compose.yml` and `.env.example`; config and logs are stored in `./data/`, and `CERTS_DIR` sets the certificate folder
- Moved `LICENSE` to the repository root

### Release v0.6.7
- Security and Stability Fixes 
- certbot updates

### Release v0.6.5
- Security and Stability Fixes