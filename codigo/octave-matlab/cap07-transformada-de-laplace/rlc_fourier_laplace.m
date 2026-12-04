% rlc_fourier_laplace.m -- Capitulo 7, Transformada de Laplace
% O mesmo circuito RLC serie visto em Laplace e em Fourier.
% L = 10 H, R = 6,28 ohm, C = 2,53 mF: f0 = 1 Hz, banda de 0,1 Hz.
% H(s) = 39,5 / (s^2 + 0,628 s + 39,5)
% Roda no GNU Octave e no MATLAB, sem pacotes extras.

num = 39.5;  den = [1 0.628 39.5];

% 1) Laplace: polos e resposta ao impulso por fracoes parciais
[r, p] = residue(num, den);            % H(s) = r1/(s-p1) + r2/(s-p2)
disp('polos:'); disp(p.');
t = linspace(0, 15, 3000);
h = real(r(1)*exp(p(1)*t) + r(2)*exp(p(2)*t));

% 2) Fourier: como os polos estao a esquerda, basta fazer s = j*w
f = linspace(0.1, 4, 2000);  w = 2*pi*f;
H = polyval(num, 1j*w) ./ polyval(den, 1j*w);
[Hmax, k] = max(abs(H));
fprintf('pico de |H| = %.2f em f = %.3f Hz\n', Hmax, f(k));

subplot(2,1,1); plot(f, abs(H)); grid on; xlabel('f (Hz)'); ylabel('|H(j\omega)|');
subplot(2,1,2); plot(t, h);      grid on; xlabel('t (s)');  ylabel('h(t)');
