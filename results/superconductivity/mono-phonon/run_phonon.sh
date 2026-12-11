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
run scf mpirun -np 14 pw.x -nk 7 -in scf.in
grep -a -E "Fermi energy|convergence has been" scf.out
run ph  mpirun -np 14 ph.x -nk 7 -in ph.in
grep -a "freq" ph.out
