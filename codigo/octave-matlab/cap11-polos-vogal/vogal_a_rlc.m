% Capitulo 8 -- A vogal "a" como um RLC (modelo fonte-filtro).
% Polos de G(s) = 13077/(s^2 + 1150 s + 2,137e7), resposta ao impulso,
% sintese da vogal com um trem de pulsos glotais (pitch de 130 Hz) e
% os valores de R, L e C de um circuito que "soa" como a vogal.
num = 13077; den = [1 1150 2.137e7];
p = roots(den);
sigma = -real(p(1)); wd = abs(imag(p(1)));
wn = sqrt(den(3)); zeta = den(2)/(2*wn);
fprintf('polos: %.1f +/- j%.1f\n', -sigma, wd);
fprintf('f oscilacao = %.0f Hz, zeta = %.3f, ts(2%%) = %.1f ms\n', ...
        wd/2/pi, zeta, 4/sigma*1e3);

% resposta ao impulso h(t) = (num/wd) e^{-sigma t} sin(wd t)
fs = 44100; t = 0:1/fs:0.5;
h = num/wd*exp(-sigma*t).*sin(wd*t);

% fonte: trem de impulsos a 130 Hz; filtro: G(s)
f0 = 130;
x = zeros(size(t)); x(round((0:1/f0:t(end))*fs) + 1) = 1;
y = conv(x, h); y = y(1:numel(t));
y = 0.8*y/max(abs(y));
audiowrite('vogal_a_sintetizada.wav', y, fs);   % sound(y, fs) para ouvir

% o mesmo modelo em um RLC serie com L = 10 mH
L = 10e-3; C = 1/(L*wn^2); R = den(2)*L;
fprintf('RLC: L = %.0f mH, C = %.2f uF, R = %.1f ohm\n', L*1e3, C*1e6, R);
