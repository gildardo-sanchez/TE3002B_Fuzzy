all: practice-exam.pdf practice-exam-solutions.pdf

practice-exam.pdf: practice-exam.tex
	pdflatex -interaction=nonstopmode practice-exam.tex >/dev/null
	pdflatex -interaction=nonstopmode practice-exam.tex >/dev/null

practice-exam-solutions.pdf: practice-exam.tex
	pdflatex -interaction=nonstopmode -jobname=practice-exam-solutions '\def\SOL{1}\input{practice-exam.tex}' >/dev/null
	pdflatex -interaction=nonstopmode -jobname=practice-exam-solutions '\def\SOL{1}\input{practice-exam.tex}' >/dev/null

clean:
	rm -f *.aux *.log *.out
