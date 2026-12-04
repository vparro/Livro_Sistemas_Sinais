% Capitulo 13 -- Filtros FIR: do ideal ao projeto por janelas.
% 1) Media movel de 7 pontos: zeros em multiplos de 2 pi/7 (o ciclo semanal).
% 2) Passa-baixas ideal com corte Wc = 0,4 pi, truncado em M = 41 coeficientes
%    (D = 20) com janelas retangular e de Hamming.
% 3) Filtra x[n] = cos(0,1 pi n) + 0,5 cos(0,7 pi n) e mede o que sobra.
% Usa so funcoes basicas (sem o pacote signal).
b7 = ones(1, 7)/7;
for k = 1:3
  W = 2*pi*k/7;
  H = sum(b7.*exp(-1j*W*(0:6)));
  fprintf('media de 7 pontos em Omega = 2 pi %d/7: |H| = %.1e\n', k, abs(H));
end

Wc = 0.4*pi; D = 20; n = -D:D;
hd = Wc/pi*ones(size(n));
hd(n ~= 0) = sin(Wc*n(n ~= 0))./(pi*n(n ~= 0));   % sin(Wc n)/(pi n)
ham = 0.54 - 0.46*cos(2*pi*(0:2*D)/(2*D));
filtros = {hd, hd.*ham}; nomes = {'retangular', 'hamming'};

w = linspace(0, pi, 512);
k = 0:399;
x = cos(0.1*pi*k) + 0.5*cos(0.7*pi*k);
for i = 1:2
  h = filtros{i};
  H = h*exp(-1j*(0:2*D)'*w);                      % resposta em frequencia
  HdB = 20*log10(abs(H) + 1e-9);
  fprintf('%-10s: maior ganho em Omega >= 0,5 pi = %.1f dB\n', nomes{i}, max(HdB(w >= 0.5*pi)));
  y = filter(h, 1, x);
  resto = y(101:end) - cos(0.1*pi*(k(101:end) - D));
  fprintf('%-10s: residuo de 0,7 pi = %.4f\n', nomes{i}, max(abs(resto)));
end
