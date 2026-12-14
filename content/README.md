# Content

Lesson content that is loaded into the SANEA platform. One folder per program and module; one file per lesson.

```text
content/
  fundamentals/module-01/lesson-01.md ... lesson-08.md
  mini-maker-camp/module-01/session-01.md ... session-08.md
  discover/l1-scratch-foundations/lesson-01.md ... lesson-12.md
  embedded-iot/s1/lesson-01.md ...
  web/s1/lesson-01.md ...
```

Start every file from `templates/lesson.md`. Write it with the `sanea-curriculum-builder` skill. Each lesson is one revision like any other document: bump its version, add a CHANGELOG line, open a pull request.
