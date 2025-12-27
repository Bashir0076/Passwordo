# Changelog

## Unreleased 1
### Added
- Introduced a `utils/` directory for shared helper code
- Added `paths.py` to centralize filesystem path handling
- Implemented `app_path()` for safe access to bundled application assets
- Implemented `data_path()` for Android-compatible writable data storage

### Changed
- Default Master-Pasword is now '1234'
- Replaced the manually managed `data/` directory with Android-safe storage using `data_path()`

### Fixed
- Corrected path handling to be compatible with Android sandboxed storage
- Fixed salt and verification key initialization logic to create them only if they do not already exist













## Unreleased 2
### Added

### Changed
- Changed (`menuscreen.py`, `menuscreen.kv`, `loginscreen.py`, `loginscreen.kv`) from `ui/components/` to `ui/` beacause it makes more sense
- Fixed the README which contained a wrong default Master-Password.

### Fixed
- app_data method didn't bring the correct path to 'main.py' directory
