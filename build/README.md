# InfyTrack study site

Deploy the contents at the repository root. Vercel serves the checked-in HTML with clean URLs. Keep vercel.json and the existing Worker configuration. No new database or AI configuration is needed by the public pages.

Run python -B build/site.py from the root after editing build/bank.json, build/study.py or build/lessons.py. The build runs the Python answer examples and updates the question bank in portal.html. Keep problem IDs stable for existing profiles. If changing a title, update the generated route and remove the old HTML only after setting a redirect.

For local verification, install Playwright for Python and its Chromium browser, then run python build/test.py. Set CHROME_PATH if using a separate Chromium binary. Run python build/preview.py to browse locally.

The public pages use local browser storage. Existing Firebase progress stays in /portal and does not sync into the new public workspace. The AI tools still depend on the existing external Worker. No user data is included. Check the deployed domain before submitting /sitemap.xml in Search Console. Local Lighthouse scores cannot predict production traffic or rankings.

## Course updates

Run `python -B build/site.py` after edits. It rebuilds the static pages, course data, dashboard bank and sitemap, and runs `build/checks.py`. The content files are the source of truth. Keep the dashboard markup in portal.html. The build derives index.html from it.

- build/course.py and build/extra.txt hold lesson text and role sequences. Lesson IDs are one-based.
- build/study.py, build/questions.txt and build/panel.txt supply the quiz, interview, flashcard and role content. Quiz records use topic, prompt, correct choice, two distractors and explanation, separated by pipes. The build shuffles choices deterministically.
- build/solutions.py and build/lessons.py supply solve functions and sample checks. build/bank.json holds descriptions and complexity. Adding sample cases also updates the browser labs.
- build/pages.py renders labs and assessment forms. runner.js loads Pyodide 0.27.7 in a separate worker in a sandboxed iframe on request. Tests are public practice checks. The browser executes the student's draft locally.
- The role schedules and practice times are editorial recommendations. Review the links in the hiring guide against new campus notices before updating any claims.
