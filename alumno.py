alumno={
    "Nombre":"Carlos",
    "Edad":15,
    "Notas":{"matemáticas":85,"física":90,"química":78}
}
print(alumno["Notas"]["física"])#
for materia,notas in alumno["Notas"].items():
    print(f"{materia}:{notas}")