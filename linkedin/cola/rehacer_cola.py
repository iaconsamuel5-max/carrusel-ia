import sys; sys.path.insert(0,"/home/claude/carrusel-ia/linkedin/cola")
import fichalib2
n,est=sys.argv[1],sys.argv[2]; sys.argv=[sys.argv[0]]
fichalib2.rehacer(f"/home/claude/carrusel-ia/linkedin/cola/ficha{n}.py",est,f"/home/claude/carrusel-ia/linkedin/cola/ficha{n}")
