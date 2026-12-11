#!/bin/bash
export OMP_NUM_THREADS=1
run() {
  name=$1; shift
  echo "$(date +%T) START $name"
  "$@" > "$name.out" 2>&1
  if ! grep -a -q "JOB DONE" "$name.out"; then
    echo "$(date +%T) FAILED $name"; grep -a -E "Error|%%%" "$name.out" | head; exit 1
  fi
  echo "$(date +%T) DONE $name"
}
run scf   mpirun -np 14 pw.x -nk 7 -in scf.in
grep -a -E "Fermi energy|convergence has been" scf.out
run bands mpirun -np 14 pw.x -nk 7 -in bands.in
run bands_pp bands.x -in bands_pp.in
run nscf  mpirun -np 14 pw.x -nk 7 -in nscf.in
grep -a "Fermi energy" nscf.out
run dos   dos.x -in dos.in
head -2 lic6.dos
