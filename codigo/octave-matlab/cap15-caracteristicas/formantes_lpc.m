% Capitulo 15 -- Extraindo caracteristicas: pitch, formantes e afinacao.
% 1) Sintetiza "a e i o u" (0,4 s cada) com pulsos glotais a f0 = 110 Hz e
%    dois ressonadores (F1 e F2) em cascata, a fs = 8 kHz.
% 2) Janelas de 30 ms com 50 % de sobreposicao (Hann).
% 3) Pitch pela autocorrelacao; formantes pelos angulos dos polos de um
%    modelo de predicao linear (LPC) de ordem 8.
% 4) Afinacao em cents em relacao a 440 Hz.
fs = 8000; f0 = 110; dur = 0.4;
nomes = 'aeiou';
F = [730 1090; 530 1840; 270 2290; 570 840; 300 870];
s = [];
for v = 1:5
  n = round(dur*fs); x = zeros(1, n); x(1:round(fs/f0):end) = 1;
  for j = 1:2
    r = exp(-pi*80/fs); W = 2*pi*F(v, j)/fs;
    x = filter(1, [1, -2*r*cos(W), r^2], x);
  end
  s = [s, x/max(abs(x))];
end
s = s + 0.003*randn(size(s));

N = round(0.030*fs); passo = floor(N/2); p = 8;
jan = 0.5 - 0.5*cos(2*pi*(0:N-1)/(N-1));
tempos = []; F1s = []; F2s = []; pitches = [];
for ini = 1:passo:numel(s)-N
  q = s(ini:ini+N-1).*jan;
  ac = conv(q, fliplr(q)); ac = ac(N:end);           % autocorrelacao, lag >= 0
  lo = floor(fs/400); hi = floor(fs/60);
  [~, i] = max(ac(lo+1:hi+1)); pitches(end+1) = fs/(lo + i - 1);
  q = filter([1 -0.9], 1, q);                         % pre-enfase
  rr = conv(q, fliplr(q)); rr = rr(N:N+p);
  a = toeplitz(rr(1:p)) \ rr(2:p+1)';                 % predicao linear
  z = roots([1; -a]);
  z = z(imag(z) > 0 & abs(z) > 0.85);
  f = sort(angle(z)*fs/(2*pi)); f = f(f > 150);
  if numel(f) >= 2
    tempos(end+1) = (ini - 1 + N/2)/fs; F1s(end+1) = f(1); F2s(end+1) = f(2);
  end
end
for v = 1:5
  sel = tempos > (v-1)*dur + 0.05 & tempos < v*dur - 0.05;
  fprintf('/%s/: F1 = %4.0f Hz (real %d), F2 = %4.0f Hz (real %d)\n', ...
          nomes(v), median(F1s(sel)), F(v,1), median(F2s(sel)), F(v,2));
end
pm = median(pitches);
fprintf('pitch = %.1f Hz; afinacao: %+.0f cents em relacao a 440 Hz\n', pm, 1200*log2(pm/440));
