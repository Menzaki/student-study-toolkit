# Publishing on GitHub

The intended repository is `Menzaki/student-study-toolkit`. This source package is not automatically published.

## Browser upload (beginner-friendly)

1. Extract the ZIP on your computer.
2. Open the `student-study-toolkit` folder and inspect its files. Review the license copyright holder and documentation before publishing.
3. Sign in to GitHub and open https://github.com/Menzaki/student-study-toolkit.
4. Choose **Add file → Upload files** (or the upload link on an empty repository).
5. Upload the files and subfolders *inside* the project folder, not the ZIP itself, keeping their directory structure. Enable hidden files in your file manager to include `.gitignore`.
6. If any files already exist, review the proposed changes before replacing them.
7. Enter a commit message such as `Add initial student toolkit implementation` and commit the changes to your repository.
8. Verify the README, LICENSE, student_toolkit folder and tests folder appear, and the repository visibility is Public if you want to share it publicly.

## Alternative: Git command line

For an existing repository, clone it first (avoids rewriting its existing history), copy the contents of the extracted project into that clone, and review the changes:
```bash
git clone https://github.com/Menzaki/student-study-toolkit.git
cd student-study-toolkit
# Copy the extracted project files and subfolders here using your file manager.
git status
git diff
git add .
git diff --cached
git commit -m "Add initial student toolkit implementation"
git push
```

Do not commit your private planner data or credentials. If GitHub asks you to authenticate, use its official authentication flow.

## Verify and maintain

Run the tests and try the features yourself. Report bugs and future work transparently. If you apply for an open-source support program, report actual project activity only; a newly published repository does not establish usage, adoption, or eligibility.
