# Changelog

## Unreleased
### Added
- Introduced a `utils/` directory for shared helper code
- Added `paths.py` to centralize filesystem path handling
- Implemented `app_path()` for safe access to bundled application assets
- Implemented `data_path()` for Android-compatible writable data storage

### Changed
- Replaced the manually managed `data/` directory with Android-safe storage using `data_path()`

### Fixed
- Corrected path handling to be compatible with Android sandboxed storage
- Fixed salt and verification key initialization logic to create them only if they do not already exist
