# The rectangular Fourier challenge

For a blind attempt, give the solver **BRIEF.md alone**. For an informed attempt read **GUIDE.md** next. The guide contains the tasks, partial proofs, limitations and commands. All data and code needed for the challenge are inside this archive. The mathematical paper is in paper/rectangular-fourier.pdf. This is a snapshot of an open investigation as of 11 December 2026. No present-day or future priority is assumed.

From the extracted root run python3 verify_release.py and python3 test.py with Python 3.10 or later. These commands use only the standard library. To test a proposed answer run python3 judge.py proposal.json after editing a copy of the sample file. For an intentionally false out-of-scope square claim run python3 judge.py --square-demo square.json. For larger experiments follow F/README.md and S/README.md. Full recreation of the numerical pilots can use the pinned requirements.txt. C++17 is needed for the large enumerations. The plotting step is optional.

The files under R/ give independent attacks and computations. L/ includes references and low-density proofs. F/ and S/ supply the pilot, rejected square hypothesis, exact rectangular comparisons, controls, scripts and evidence. E/renyi.md is a separate conditional deduction. The all-subject candidate register is in the full research archive.
