% Capitulo 9 -- Amostragem e quantizacao.
% 1) A mangueira filmada a 24 quadros por segundo: senoides de 23, 24 e 25 Hz
%    amostradas a fs = 24 Hz parecem ter -1, 0 e +1 Hz.
% 2) Quantizacao de uma senoide de amplitude maxima com b bits:
%    a relacao sinal-ruido medida se aproxima de 6,02 b + 1,76 dB.
fs = 24;
k = 0:47;                                % dois segundos de "video"
for f = [23 24 25]
  x = sin(2*pi*f*k/fs);
  f_ap = f - fs*round(f/fs);             % frequencia aparente em [-fs/2, fs/2]
  y = sin(2*pi*f_ap*k/fs);
  fprintf('f = %d Hz -> aparente %+d Hz, mesmas amostras: %d\n', ...
          f, f_ap, double(max(abs(x - y)) < 1e-9));
end

t = (0:99999)/44100;
x = sin(2*pi*440*t);                     % La 440 Hz em escala cheia
for b = [3 8 16]
  delta = 2/2^b;                         % faixa de -1 a 1 dividida em 2^b niveis
  xq = min(max(delta*(floor(x/delta) + 0.5), -1), 1);
  snr = 10*log10(mean(x.^2)/mean((x - xq).^2));
  fprintf('b = %2d bits: SNR medida %5.1f dB, teoria %5.1f dB\n', ...
          b, snr, 6.02*b + 1.76);
end
