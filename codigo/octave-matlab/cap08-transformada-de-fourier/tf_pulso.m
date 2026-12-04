% tf_pulso.m -- Capitulo 6, Transformada de Fourier
% Calcula numericamente a transformada de Fourier de um pulso de
% amplitude A e largura tau, centrado em t = 0, e compara com a
% formula analitica X(w) = A*tau*sinc(w*tau/(2*pi)).
% Roda no GNU Octave e no MATLAB (sinc vem do pacote signal no Octave;
% aqui ela e escrita a mao para nao depender de pacote).

A = 1; tau = 0.5;                         % pulso de 1 V por 0,5 s
t = linspace(-2, 2, 4001);                % tempo, com folga
x = A*(abs(t) < tau/2);                   % o pulso
w = linspace(-40, 40, 801);               % frequencias (rad/s)

X = zeros(size(w));
for k = 1:numel(w)                        % integral de definicao
  X(k) = trapz(t, x.*exp(-1j*w(k)*t));
end

sinc_ = @(u) (u == 0) + (u ~= 0).*sin(pi*u)./(pi*u + (u == 0));
Xa = A*tau*sinc_(w*tau/(2*pi));           % formula analitica

fprintf('maior diferenca entre numerico e analitico: %.1e\n', max(abs(X - Xa)));
fprintf('primeiro nulo em w = 2*pi/tau = %.2f rad/s\n', 2*pi/tau);

plot(w, real(X), w, Xa, '--'); grid on
xlabel('\omega (rad/s)'); legend('numerico', 'analitico');
