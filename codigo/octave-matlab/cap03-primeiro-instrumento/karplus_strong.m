% Karplus-Strong: uma corda feita de software.
% y[n] = x[n] + (y[n-N] + y[n-N-1])/2, com x[n] um ruido curto de N amostras.
% Gera um La4 (440 Hz) de 2 s e grava em la_ks.wav.
fs = 44100;  f0 = 440;  dur = 2;
N = round(fs/f0 - 0.5);              % atraso: a media soma meia amostra
L = dur*fs;
x = zeros(1, L);
s = 1;                               % gerador de Park-Miller: mesmo ruido
for k = 1:N                          % em Octave e em Python
  s = mod(16807*s, 2147483647);
  x(k) = 2*s/2147483647 - 1;         % a "palhetada"
end
% a recorrencia inteira como um filtro: y = x + 0.5 y[n-N] + 0.5 y[n-N-1]
a = [1 zeros(1, N-1) -0.5 -0.5];
y = filter(1, a, x);
z = @(v) round(v*1e4)/1e4 + 0;
E = zeros(1, 20);
for k = 1:20
  E(k) = sum(y((k-1)*4410 + (1:4410)).^2);   % energia em janelas de 0,1 s
end
tau = -0.1/log(sqrt(E(6)/E(5)));
printf('N = %d amostras de atraso, f0 = fs/(N+1/2) = %.2f Hz\n', N, fs/(N+0.5));
printf('pico |y| = %.4f; energia em 0,4-0,5 s / 0,0-0,1 s = %.4f\n', ...
       z(max(abs(y))), z(E(5)/E(1)));
printf('constante de tempo do envelope ~ %.3f s\n', z(tau));
audiowrite('la_ks.wav', 0.9*y/max(abs(y)), fs);
% sound(y/max(abs(y)), fs);          % descomente para ouvir
