% Capitulo 2 -- Sistemas: o computador como simulador.
% 1) RC (RC = 1 s) com entrada degrau, pelo metodo de Euler, comparado com
%    a solucao exata y = 1 - e^{-t}.
% 2) Tanque de nivel nao linear A h' = K1 u - K2 sqrt(h), partindo vazio,
%    com u = 2,24 V: o nivel converge para cerca de 5 m.
% 3) Teste de linearidade: dobrar u dobra o nivel final? (Nao.)
RC = 1; tf = 5;
for T = [0.5 0.1 0.01]
  n = round(tf/T); y = zeros(1, n+1);
  for k = 1:n
    y(k+1) = y(k) + T/RC*(1 - y(k));      % entrada degrau x = 1
  end
  t = (0:n)*T;
  fprintf('Euler T = %4.2f s: erro max = %.4f\n', T, max(abs(y - (1 - exp(-t)))));
end

A = 1; K1 = 1; K2 = 1; T = 0.01; tf = 200;
hf = zeros(1, 2); us = [2.24 4.48];
for i = 1:2
  h = 0;
  for k = 1:round(tf/T)
    h = max(h + T/A*(K1*us(i) - K2*sqrt(h)), 0);
  end
  hf(i) = h;
end
fprintf('tanque: u = 2,24 V -> h = %.2f m; u = 4,48 V -> h = %.2f m (razao %.1f)\n', ...
        hf(1), hf(2), hf(2)/hf(1));
