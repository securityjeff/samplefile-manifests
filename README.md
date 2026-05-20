# SampleFile.com — Sample File Manifests

> Free, SHA256-verified sample files for testing and development.
> **13 categories · 152+ formats · 858+ files · No signup required**

This repository contains machine-readable manifests for every file hosted at [samplefile.com](https://samplefile.com).
Use these in CI pipelines, test fixtures, automation scripts, and integration tests.

## Quick Start

```bash
# Get a random PDF sample file
curl -s "https://samplefile.com/samples/api/random?format=pdf" | jq -r '.download_url'

# Download it
curl -L -o sample.pdf "$(curl -s 'https://samplefile.com/samples/api/random?format=pdf' | jq -r '.download_url')"

# List all MP4 files
curl -s "https://samplefile.com/samples/api/files?format=mp4" | jq '.files[].name'

# Get full MP4 manifest with SHA256 checksums
curl -s "https://samplefile.com/samples/video/mp4/manifest.json"
```

## API

All endpoints are public, no auth required, CORS enabled.

| Endpoint | Description |
|---|---|
| `GET https://samplefile.com/samples/api/random` | Random file. Params: `format`, `category`, `use_case` |
| `GET https://samplefile.com/samples/api/files` | Filtered file list. Params: `format`, `category`, `use_case`, `min_size_mb`, `max_size_mb`, `limit` |
| `GET https://samplefile.com/samples/api/formats.json` | All formats with file counts and URLs |
| `GET https://samplefile.com/samples/{category}/{format}/manifest.json` | Per-format manifest with all files and checksums |

→ Full API reference: [https://samplefile.com/tools/api/](https://samplefile.com/tools/api/)

## Repository Layout

```
manifests/
  all-files.json          # Every file across all formats
  all-files.csv           # Same data as CSV
  by-format/
    mp4.json
    pdf.json
    csv.json
    ...                   # One file per format
  by-category/
    video.json
    audio.json
    document.json
    ...                   # One file per category
  by-use-case/
    upload-testing.json
    parser-regression.json
    performance-benchmark.json
examples/
  curl-examples.md
  python-download.py
  node-download.js
  powershell-download.ps1
```

## Use Cases

| Slug | Description |
|---|---|
| `upload-testing` | Upload endpoints, multipart forms, file acceptance |
| `parser-regression` | Parsers, extractors, format readers |
| `performance-benchmark` | Throughput, latency, scalability |

```bash
# Files for upload testing
curl -s "https://samplefile.com/samples/api/files?use_case=upload-testing"

# Random CSV for parser regression
curl -s "https://samplefile.com/samples/api/random?format=csv&use_case=parser-regression"
```

## Categories

| Category | Formats | Files |
|---|---|---|
| [archive](https://samplefile.com/samples/archive/) | 11 | 111 |
| [audio](https://samplefile.com/samples/audio/) | 11 | 56 |
| [certificate](https://samplefile.com/samples/certificate/) | 4 | 21 |
| [code](https://samplefile.com/samples/code/) | 26 | 122 |
| [data](https://samplefile.com/samples/data/) | 32 | 171 |
| [document](https://samplefile.com/samples/document/) | 19 | 157 |
| [ebook](https://samplefile.com/samples/ebook/) | 2 | 8 |
| [font](https://samplefile.com/samples/font/) | 4 | 4 |
| [image](https://samplefile.com/samples/image/) | 14 | 70 |
| [log](https://samplefile.com/samples/log/) | 4 | 20 |
| [subtitle](https://samplefile.com/samples/subtitle/) | 4 | 16 |
| [three-d](https://samplefile.com/samples/three-d/) | 9 | 35 |
| [video](https://samplefile.com/samples/video/) | 12 | 67 |

## All Formats

| Format | Category | Files | Manifest |
|---|---|---|---|
| [7z](https://samplefile.com/samples/archive/7z/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/7z/manifest.json) |
| [bz2](https://samplefile.com/samples/archive/bz2/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/bz2/manifest.json) |
| [gz](https://samplefile.com/samples/archive/gz/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/gz/manifest.json) |
| [rar](https://samplefile.com/samples/archive/rar/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/rar/manifest.json) |
| [tar](https://samplefile.com/samples/archive/tar/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/tar/manifest.json) |
| [tar.xz](https://samplefile.com/samples/archive/tar.xz/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/tar.xz/manifest.json) |
| [tbz2](https://samplefile.com/samples/archive/tbz2/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/tbz2/manifest.json) |
| [tgz](https://samplefile.com/samples/archive/tgz/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/tgz/manifest.json) |
| [xz](https://samplefile.com/samples/archive/xz/) | archive | 4 | [manifest.json](https://samplefile.com/samples/archive/xz/manifest.json) |
| [zip](https://samplefile.com/samples/archive/zip/) | archive | 67 | [manifest.json](https://samplefile.com/samples/archive/zip/manifest.json) |
| [zst](https://samplefile.com/samples/archive/zst/) | archive | 8 | [manifest.json](https://samplefile.com/samples/archive/zst/manifest.json) |
| [aac](https://samplefile.com/samples/audio/aac/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/aac/manifest.json) |
| [aiff](https://samplefile.com/samples/audio/aiff/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/aiff/manifest.json) |
| [flac](https://samplefile.com/samples/audio/flac/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/flac/manifest.json) |
| [m4a](https://samplefile.com/samples/audio/m4a/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/m4a/manifest.json) |
| [mid](https://samplefile.com/samples/audio/mid/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/mid/manifest.json) |
| [mp3](https://samplefile.com/samples/audio/mp3/) | audio | 7 | [manifest.json](https://samplefile.com/samples/audio/mp3/manifest.json) |
| [ogg](https://samplefile.com/samples/audio/ogg/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/ogg/manifest.json) |
| [opus](https://samplefile.com/samples/audio/opus/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/opus/manifest.json) |
| [pcm](https://samplefile.com/samples/audio/pcm/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/pcm/manifest.json) |
| [wav](https://samplefile.com/samples/audio/wav/) | audio | 13 | [manifest.json](https://samplefile.com/samples/audio/wav/manifest.json) |
| [wma](https://samplefile.com/samples/audio/wma/) | audio | 4 | [manifest.json](https://samplefile.com/samples/audio/wma/manifest.json) |
| [crt](https://samplefile.com/samples/certificate/crt/) | certificate | 6 | [manifest.json](https://samplefile.com/samples/certificate/crt/manifest.json) |
| [csr](https://samplefile.com/samples/certificate/csr/) | certificate | 2 | [manifest.json](https://samplefile.com/samples/certificate/csr/manifest.json) |
| [key](https://samplefile.com/samples/certificate/key/) | certificate | 6 | [manifest.json](https://samplefile.com/samples/certificate/key/manifest.json) |
| [pem](https://samplefile.com/samples/certificate/pem/) | certificate | 7 | [manifest.json](https://samplefile.com/samples/certificate/pem/manifest.json) |
| [bat](https://samplefile.com/samples/code/bat/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/bat/manifest.json) |
| [c](https://samplefile.com/samples/code/c/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/c/manifest.json) |
| [cpp](https://samplefile.com/samples/code/cpp/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/cpp/manifest.json) |
| [css](https://samplefile.com/samples/code/css/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/css/manifest.json) |
| [csv](https://samplefile.com/samples/code/csv/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/csv/manifest.json) |
| [curl](https://samplefile.com/samples/code/curl/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/curl/manifest.json) |
| [dart](https://samplefile.com/samples/code/dart/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/dart/manifest.json) |
| [go](https://samplefile.com/samples/code/go/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/go/manifest.json) |
| [html](https://samplefile.com/samples/code/html/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/html/manifest.json) |
| [http](https://samplefile.com/samples/code/http/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/http/manifest.json) |
| [java](https://samplefile.com/samples/code/java/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/java/manifest.json) |
| [js](https://samplefile.com/samples/code/js/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/js/manifest.json) |
| [json](https://samplefile.com/samples/code/json/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/json/manifest.json) |
| [kt](https://samplefile.com/samples/code/kt/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/kt/manifest.json) |
| [lua](https://samplefile.com/samples/code/lua/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/lua/manifest.json) |
| [php](https://samplefile.com/samples/code/php/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/php/manifest.json) |
| [ps1](https://samplefile.com/samples/code/ps1/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/ps1/manifest.json) |
| [py](https://samplefile.com/samples/code/py/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/py/manifest.json) |
| [r](https://samplefile.com/samples/code/r/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/r/manifest.json) |
| [rb](https://samplefile.com/samples/code/rb/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/rb/manifest.json) |
| [rs](https://samplefile.com/samples/code/rs/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/rs/manifest.json) |
| [scala](https://samplefile.com/samples/code/scala/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/scala/manifest.json) |
| [sh](https://samplefile.com/samples/code/sh/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/sh/manifest.json) |
| [swift](https://samplefile.com/samples/code/swift/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/swift/manifest.json) |
| [ts](https://samplefile.com/samples/code/ts/) | code | 6 | [manifest.json](https://samplefile.com/samples/code/ts/manifest.json) |
| [xml](https://samplefile.com/samples/code/xml/) | code | 4 | [manifest.json](https://samplefile.com/samples/code/xml/manifest.json) |
| [arrow](https://samplefile.com/samples/data/arrow/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/arrow/manifest.json) |
| [avro](https://samplefile.com/samples/data/avro/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/avro/manifest.json) |
| [bson](https://samplefile.com/samples/data/bson/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/bson/manifest.json) |
| [cfg](https://samplefile.com/samples/data/cfg/) | data | 6 | [manifest.json](https://samplefile.com/samples/data/cfg/manifest.json) |
| [conf](https://samplefile.com/samples/data/conf/) | data | 6 | [manifest.json](https://samplefile.com/samples/data/conf/manifest.json) |
| [cookie](https://samplefile.com/samples/data/cookie/) | data | 4 | [manifest.json](https://samplefile.com/samples/data/cookie/manifest.json) |
| [edifact](https://samplefile.com/samples/data/edifact/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/edifact/manifest.json) |
| [env](https://samplefile.com/samples/data/env/) | data | 9 | [manifest.json](https://samplefile.com/samples/data/env/manifest.json) |
| [geojson](https://samplefile.com/samples/data/geojson/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/geojson/manifest.json) |
| [graphql](https://samplefile.com/samples/data/graphql/) | data | 9 | [manifest.json](https://samplefile.com/samples/data/graphql/manifest.json) |
| [har](https://samplefile.com/samples/data/har/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/har/manifest.json) |
| [hcl](https://samplefile.com/samples/data/hcl/) | data | 6 | [manifest.json](https://samplefile.com/samples/data/hcl/manifest.json) |
| [hdf5](https://samplefile.com/samples/data/hdf5/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/hdf5/manifest.json) |
| [ini](https://samplefile.com/samples/data/ini/) | data | 9 | [manifest.json](https://samplefile.com/samples/data/ini/manifest.json) |
| [jsonl](https://samplefile.com/samples/data/jsonl/) | data | 9 | [manifest.json](https://samplefile.com/samples/data/jsonl/manifest.json) |
| [jwt](https://samplefile.com/samples/data/jwt/) | data | 4 | [manifest.json](https://samplefile.com/samples/data/jwt/manifest.json) |
| [msgpack](https://samplefile.com/samples/data/msgpack/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/msgpack/manifest.json) |
| [ndjson](https://samplefile.com/samples/data/ndjson/) | data | 9 | [manifest.json](https://samplefile.com/samples/data/ndjson/manifest.json) |
| [netcdf](https://samplefile.com/samples/data/netcdf/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/netcdf/manifest.json) |
| [ofx](https://samplefile.com/samples/data/ofx/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/ofx/manifest.json) |
| [orc](https://samplefile.com/samples/data/orc/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/orc/manifest.json) |
| [parquet](https://samplefile.com/samples/data/parquet/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/parquet/manifest.json) |
| [properties](https://samplefile.com/samples/data/properties/) | data | 6 | [manifest.json](https://samplefile.com/samples/data/properties/manifest.json) |
| [proto](https://samplefile.com/samples/data/proto/) | data | 9 | [manifest.json](https://samplefile.com/samples/data/proto/manifest.json) |
| [qbo](https://samplefile.com/samples/data/qbo/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/qbo/manifest.json) |
| [qif](https://samplefile.com/samples/data/qif/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/qif/manifest.json) |
| [session](https://samplefile.com/samples/data/session/) | data | 4 | [manifest.json](https://samplefile.com/samples/data/session/manifest.json) |
| [sql](https://samplefile.com/samples/data/sql/) | data | 14 | [manifest.json](https://samplefile.com/samples/data/sql/manifest.json) |
| [sqlite](https://samplefile.com/samples/data/sqlite/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/sqlite/manifest.json) |
| [toml](https://samplefile.com/samples/data/toml/) | data | 9 | [manifest.json](https://samplefile.com/samples/data/toml/manifest.json) |
| [x12](https://samplefile.com/samples/data/x12/) | data | 3 | [manifest.json](https://samplefile.com/samples/data/x12/manifest.json) |
| [yaml](https://samplefile.com/samples/data/yaml/) | data | 10 | [manifest.json](https://samplefile.com/samples/data/yaml/manifest.json) |
| [csv](https://samplefile.com/samples/document/csv/) | document | 22 | [manifest.json](https://samplefile.com/samples/document/csv/manifest.json) |
| [docx](https://samplefile.com/samples/document/docx/) | document | 8 | [manifest.json](https://samplefile.com/samples/document/docx/manifest.json) |
| [eml](https://samplefile.com/samples/document/eml/) | document | 3 | [manifest.json](https://samplefile.com/samples/document/eml/manifest.json) |
| [epub](https://samplefile.com/samples/document/epub/) | document | 4 | [manifest.json](https://samplefile.com/samples/document/epub/manifest.json) |
| [html](https://samplefile.com/samples/document/html/) | document | 6 | [manifest.json](https://samplefile.com/samples/document/html/manifest.json) |
| [ics](https://samplefile.com/samples/document/ics/) | document | 3 | [manifest.json](https://samplefile.com/samples/document/ics/manifest.json) |
| [json](https://samplefile.com/samples/document/json/) | document | 22 | [manifest.json](https://samplefile.com/samples/document/json/manifest.json) |
| [mbox](https://samplefile.com/samples/document/mbox/) | document | 2 | [manifest.json](https://samplefile.com/samples/document/mbox/manifest.json) |
| [md](https://samplefile.com/samples/document/md/) | document | 8 | [manifest.json](https://samplefile.com/samples/document/md/manifest.json) |
| [mobi](https://samplefile.com/samples/document/mobi/) | document | 4 | [manifest.json](https://samplefile.com/samples/document/mobi/manifest.json) |
| [odt](https://samplefile.com/samples/document/odt/) | document | 4 | [manifest.json](https://samplefile.com/samples/document/odt/manifest.json) |
| [pdf](https://samplefile.com/samples/document/pdf/) | document | 21 | [manifest.json](https://samplefile.com/samples/document/pdf/manifest.json) |
| [pptx](https://samplefile.com/samples/document/pptx/) | document | 5 | [manifest.json](https://samplefile.com/samples/document/pptx/manifest.json) |
| [rtf](https://samplefile.com/samples/document/rtf/) | document | 4 | [manifest.json](https://samplefile.com/samples/document/rtf/manifest.json) |
| [tsv](https://samplefile.com/samples/document/tsv/) | document | 9 | [manifest.json](https://samplefile.com/samples/document/tsv/manifest.json) |
| [txt](https://samplefile.com/samples/document/txt/) | document | 14 | [manifest.json](https://samplefile.com/samples/document/txt/manifest.json) |
| [vcf](https://samplefile.com/samples/document/vcf/) | document | 3 | [manifest.json](https://samplefile.com/samples/document/vcf/manifest.json) |
| [xlsx](https://samplefile.com/samples/document/xlsx/) | document | 4 | [manifest.json](https://samplefile.com/samples/document/xlsx/manifest.json) |
| [xml](https://samplefile.com/samples/document/xml/) | document | 11 | [manifest.json](https://samplefile.com/samples/document/xml/manifest.json) |
| [epub](https://samplefile.com/samples/ebook/epub/) | ebook | 4 | [manifest.json](https://samplefile.com/samples/ebook/epub/manifest.json) |
| [mobi](https://samplefile.com/samples/ebook/mobi/) | ebook | 4 | [manifest.json](https://samplefile.com/samples/ebook/mobi/manifest.json) |
| [eot](https://samplefile.com/samples/font/eot/) | font | 1 | [manifest.json](https://samplefile.com/samples/font/eot/manifest.json) |
| [otf](https://samplefile.com/samples/font/otf/) | font | 1 | [manifest.json](https://samplefile.com/samples/font/otf/manifest.json) |
| [ttf](https://samplefile.com/samples/font/ttf/) | font | 1 | [manifest.json](https://samplefile.com/samples/font/ttf/manifest.json) |
| [woff2](https://samplefile.com/samples/font/woff2/) | font | 1 | [manifest.json](https://samplefile.com/samples/font/woff2/manifest.json) |
| [avif](https://samplefile.com/samples/image/avif/) | image | 4 | [manifest.json](https://samplefile.com/samples/image/avif/manifest.json) |
| [bmp](https://samplefile.com/samples/image/bmp/) | image | 7 | [manifest.json](https://samplefile.com/samples/image/bmp/manifest.json) |
| [dcm](https://samplefile.com/samples/image/dcm/) | image | 3 | [manifest.json](https://samplefile.com/samples/image/dcm/manifest.json) |
| [eps](https://samplefile.com/samples/image/eps/) | image | 3 | [manifest.json](https://samplefile.com/samples/image/eps/manifest.json) |
| [gif](https://samplefile.com/samples/image/gif/) | image | 7 | [manifest.json](https://samplefile.com/samples/image/gif/manifest.json) |
| [heic](https://samplefile.com/samples/image/heic/) | image | 4 | [manifest.json](https://samplefile.com/samples/image/heic/manifest.json) |
| [ico](https://samplefile.com/samples/image/ico/) | image | 1 | [manifest.json](https://samplefile.com/samples/image/ico/manifest.json) |
| [jpeg](https://samplefile.com/samples/image/jpeg/) | image | 6 | [manifest.json](https://samplefile.com/samples/image/jpeg/manifest.json) |
| [nii](https://samplefile.com/samples/image/nii/) | image | 3 | [manifest.json](https://samplefile.com/samples/image/nii/manifest.json) |
| [png](https://samplefile.com/samples/image/png/) | image | 9 | [manifest.json](https://samplefile.com/samples/image/png/manifest.json) |
| [psd](https://samplefile.com/samples/image/psd/) | image | 3 | [manifest.json](https://samplefile.com/samples/image/psd/manifest.json) |
| [svg](https://samplefile.com/samples/image/svg/) | image | 7 | [manifest.json](https://samplefile.com/samples/image/svg/manifest.json) |
| [tiff](https://samplefile.com/samples/image/tiff/) | image | 9 | [manifest.json](https://samplefile.com/samples/image/tiff/manifest.json) |
| [webp](https://samplefile.com/samples/image/webp/) | image | 4 | [manifest.json](https://samplefile.com/samples/image/webp/manifest.json) |
| [accesslog](https://samplefile.com/samples/log/accesslog/) | log | 5 | [manifest.json](https://samplefile.com/samples/log/accesslog/manifest.json) |
| [json](https://samplefile.com/samples/log/json/) | log | 5 | [manifest.json](https://samplefile.com/samples/log/json/manifest.json) |
| [syslog](https://samplefile.com/samples/log/syslog/) | log | 5 | [manifest.json](https://samplefile.com/samples/log/syslog/manifest.json) |
| [trace](https://samplefile.com/samples/log/trace/) | log | 5 | [manifest.json](https://samplefile.com/samples/log/trace/manifest.json) |
| [ass](https://samplefile.com/samples/subtitle/ass/) | subtitle | 4 | [manifest.json](https://samplefile.com/samples/subtitle/ass/manifest.json) |
| [sbv](https://samplefile.com/samples/subtitle/sbv/) | subtitle | 4 | [manifest.json](https://samplefile.com/samples/subtitle/sbv/manifest.json) |
| [srt](https://samplefile.com/samples/subtitle/srt/) | subtitle | 4 | [manifest.json](https://samplefile.com/samples/subtitle/srt/manifest.json) |
| [vtt](https://samplefile.com/samples/subtitle/vtt/) | subtitle | 4 | [manifest.json](https://samplefile.com/samples/subtitle/vtt/manifest.json) |
| [3mf](https://samplefile.com/samples/three-d/3mf/) | three-d | 3 | [manifest.json](https://samplefile.com/samples/three-d/3mf/manifest.json) |
| [dxf](https://samplefile.com/samples/three-d/dxf/) | three-d | 3 | [manifest.json](https://samplefile.com/samples/three-d/dxf/manifest.json) |
| [glb](https://samplefile.com/samples/three-d/glb/) | three-d | 3 | [manifest.json](https://samplefile.com/samples/three-d/glb/manifest.json) |
| [gltf](https://samplefile.com/samples/three-d/gltf/) | three-d | 4 | [manifest.json](https://samplefile.com/samples/three-d/gltf/manifest.json) |
| [iges](https://samplefile.com/samples/three-d/iges/) | three-d | 2 | [manifest.json](https://samplefile.com/samples/three-d/iges/manifest.json) |
| [obj](https://samplefile.com/samples/three-d/obj/) | three-d | 7 | [manifest.json](https://samplefile.com/samples/three-d/obj/manifest.json) |
| [ply](https://samplefile.com/samples/three-d/ply/) | three-d | 3 | [manifest.json](https://samplefile.com/samples/three-d/ply/manifest.json) |
| [step](https://samplefile.com/samples/three-d/step/) | three-d | 3 | [manifest.json](https://samplefile.com/samples/three-d/step/manifest.json) |
| [stl](https://samplefile.com/samples/three-d/stl/) | three-d | 7 | [manifest.json](https://samplefile.com/samples/three-d/stl/manifest.json) |
| [3gp](https://samplefile.com/samples/video/3gp/) | video | 4 | [manifest.json](https://samplefile.com/samples/video/3gp/manifest.json) |
| [avi](https://samplefile.com/samples/video/avi/) | video | 5 | [manifest.json](https://samplefile.com/samples/video/avi/manifest.json) |
| [flv](https://samplefile.com/samples/video/flv/) | video | 4 | [manifest.json](https://samplefile.com/samples/video/flv/manifest.json) |
| [m4v](https://samplefile.com/samples/video/m4v/) | video | 4 | [manifest.json](https://samplefile.com/samples/video/m4v/manifest.json) |
| [mkv](https://samplefile.com/samples/video/mkv/) | video | 4 | [manifest.json](https://samplefile.com/samples/video/mkv/manifest.json) |
| [mov](https://samplefile.com/samples/video/mov/) | video | 5 | [manifest.json](https://samplefile.com/samples/video/mov/manifest.json) |
| [mp4](https://samplefile.com/samples/video/mp4/) | video | 17 | [manifest.json](https://samplefile.com/samples/video/mp4/manifest.json) |
| [mpeg](https://samplefile.com/samples/video/mpeg/) | video | 5 | [manifest.json](https://samplefile.com/samples/video/mpeg/manifest.json) |
| [ogv](https://samplefile.com/samples/video/ogv/) | video | 4 | [manifest.json](https://samplefile.com/samples/video/ogv/manifest.json) |
| [ts](https://samplefile.com/samples/video/ts/) | video | 4 | [manifest.json](https://samplefile.com/samples/video/ts/manifest.json) |
| [webm](https://samplefile.com/samples/video/webm/) | video | 7 | [manifest.json](https://samplefile.com/samples/video/webm/manifest.json) |
| [wmv](https://samplefile.com/samples/video/wmv/) | video | 4 | [manifest.json](https://samplefile.com/samples/video/wmv/manifest.json) |

## Examples

### Python

```python
import requests

# Download a random PDF
meta = requests.get("https://samplefile.com/samples/api/random?format=pdf").json()
resp = requests.get(meta["download_url"])
with open(meta["name"], "wb") as f:
    f.write(resp.content)
print(f"Downloaded {meta['name']} (SHA256: {meta['sha256']})")

# Verify integrity
import hashlib
assert hashlib.sha256(resp.content).hexdigest() == meta["sha256"]
```

### Node.js

```js
const meta = await fetch("https://samplefile.com/samples/api/random?format=pdf").then(r => r.json());
const file = await fetch(meta.download_url);
const buf = Buffer.from(await file.arrayBuffer());
require("fs").writeFileSync(meta.name, buf);
console.log(`Downloaded ${meta.name} (${meta.size_human})`);
```

### pytest fixture

```python
import pytest, requests, hashlib

@pytest.fixture
def sample_pdf(tmp_path):
    meta = requests.get("https://samplefile.com/samples/api/random?format=pdf").json()
    data = requests.get(meta["download_url"]).content
    assert hashlib.sha256(data).hexdigest() == meta["sha256"]
    p = tmp_path / meta["name"]
    p.write_bytes(data)
    return p
```

### Playwright

```js
import { test, expect } from "@playwright/test";
import fetch from "node-fetch";
import fs from "fs";

test.beforeAll(async () => {
  const meta = await fetch("https://samplefile.com/samples/api/random?format=pdf").then(r => r.json());
  const buf = await fetch(meta.download_url).then(r => r.arrayBuffer());
  fs.writeFileSync("fixture.pdf", Buffer.from(buf));
});
```

### Cypress

```js
Cypress.Commands.add("fetchSampleFile", (format) => {
  return cy.request("https://samplefile.com/samples/api/random?format=" + format).then(resp => {
    return cy.request({ url: resp.body.download_url, encoding: "binary" }).then(file => ({
      name: resp.body.name,
      content: file.body,
      mimeType: resp.body.mime_type,
    }));
  });
});
```

---

*Generated: 2026-05-20T18:34:01Z*
*Source: [https://samplefile.com](https://samplefile.com)*
