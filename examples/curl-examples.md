# curl Examples — SampleFile.com
# All URLs are public, no auth required.

## Random file by format
curl -s "https://samplefile.com/samples/api/random?format=7z"
curl -s "https://samplefile.com/samples/api/random?format=bz2"
curl -s "https://samplefile.com/samples/api/random?format=gz"
curl -s "https://samplefile.com/samples/api/random?format=rar"
curl -s "https://samplefile.com/samples/api/random?format=tar"
curl -s "https://samplefile.com/samples/api/random?format=tar.xz"
curl -s "https://samplefile.com/samples/api/random?format=tbz2"
curl -s "https://samplefile.com/samples/api/random?format=tgz"
curl -s "https://samplefile.com/samples/api/random?format=xz"
curl -s "https://samplefile.com/samples/api/random?format=zip"
curl -s "https://samplefile.com/samples/api/random?format=zst"
curl -s "https://samplefile.com/samples/api/random?format=aac"

## Download a specific format's starter file
META=$(curl -s "https://samplefile.com/samples/api/random?format=pdf")
URL=$(echo "$META" | jq -r '.download_url')
NAME=$(echo "$META" | jq -r '.name')
curl -L -o "$NAME" "$URL"

## Verify SHA256
curl -s "https://samplefile.com/samples/video/mp4/manifest.json" \
  | jq -r '.files[] | .sha256 + "  " + .name' > SHA256SUMS
shasum -a 256 -c SHA256SUMS

## Filter by use case
curl -s "https://samplefile.com/samples/api/files?use_case=upload-testing"
curl -s "https://samplefile.com/samples/api/files?use_case=parser-regression&format=csv"
curl -s "https://samplefile.com/samples/api/files?use_case=performance-benchmark&min_size_mb=10"

## All formats index
curl -s "https://samplefile.com/samples/api/formats.json" | jq '.[].ftype'
