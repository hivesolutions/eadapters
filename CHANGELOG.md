# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

*

### Changed

* Python 3.13, 3.14 and 3.15 in the continuous integration pipeline
* Titles in the steps of the CI workflows
* Line endings of the files normalized to LF

### Fixed

*

## [0.4.8] - 2026-12-09

### Changed

* Python release candidate dropped from the CI, as the latest pytest fails on its image

### Fixed

* Products, sections, brands, seasons, categories, collections, colors and stores that do not exist in Budy raising a request error instead of not found

## [0.4.7] - 2026-10-14

### Added

* Support for the notes of orders - [#193](https://github.com/hivesolutions/ustore-neo/issues/193)

## [0.4.6] - 2026-10-14

### Added

* Support for the gift slip option in orders

## [0.4.5] - 2026-05-31

### Fixed

* Paging support when listing a customer's orders

## [0.4.4] - 2025-01-03

### Added

* Support for MBWay

### Changed

* Ran black in the codebase

## [0.4.3] - 2023-05-09

### Added

* Initial support for the Store information in `BDOrder`

## [0.4.2] - 2023-05-03

### Added

* `EStore` and `BStore` entities
* Support for the `set_store_order()` method

## [0.4.1] - 2022-06-25

### Changed

* GitHub Actions based deployment

## [0.4.0] - 2022-06-25

### Added

* Support for the quote related methods
