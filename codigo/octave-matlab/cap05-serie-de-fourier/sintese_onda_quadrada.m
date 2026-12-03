% sintese_onda_quadrada.m -- Capitulo 5, Serie de Fourier
% Sintese da onda quadrada de amplitude 1 e periodo 2*pi
% somando as N primeiras harmonicas impares: b_n = 4/(n*pi).
% Roda no GNU Octave e no MATLAB.

t = linspace(-2*pi, 2*pi, 2000);          % eixo do tempo
x = sign(sin(t));                          % onda quadrada "exata"

N = 7;                                     % ultima harmonica usada
xN = zeros(size(t));
for n = 1:2:N                              % so harmonicas impares
  bn = 4/(n*pi);
  xN = xN + bn*sin(n*t);
end

% Potencia: a onda quadrada tem potencia 1; cada harmonica leva bn^2/2
n = 1:2:N;
Pacum = cumsum((4./(n*pi)).^2/2);
fprintf('ate n = %d: %5.1f %% da potencia\n', [n; 100*Pacum]);

plot(t, x, 'k', t, xN, 'LineWidth', 1.2); grid on
xlabel('t'); legend('x(t)', sprintf('soma ate n = %d', N));
