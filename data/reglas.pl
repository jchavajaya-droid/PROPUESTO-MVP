% BASE DE CONOCIMIENTO: SISTEMA EXPERTO SIMPLE
% Hechos sobre síntomas y enfermedades
sintoma(paciente_uno, fiebre).
sintoma(paciente_uno, tos).
sintoma(paciente_dos, cansancio).

% Reglas de diagnóstico
enfermedad(X, gripe) :- sintoma(X, fiebre), sintoma(X, tos).
enfermedad(X, anemia) :- sintoma(X, cansancio).

% Regla para determinar si un paciente necesita descanso
necesita_descanso(X) :- enfermedad(X, _).

% Instrucción: Para consultar, use enfermedad(paciente_uno, E).
