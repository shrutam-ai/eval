# Local datasets

Keep recordings and reference transcripts on your local machine only.
Never commit them or include personal data in issues or logs.

The calls-v0 configuration expects these paths relative to the repository root.

```text
data/calls-v0/audio/*.wav
data/calls-v0/answer_key.csv
```

The CSV holds the reference transcripts for the recordings.
Git ignores everything under data/ except this guide.
