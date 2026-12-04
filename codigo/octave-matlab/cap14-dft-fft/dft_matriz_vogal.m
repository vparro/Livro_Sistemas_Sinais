% Capitulo 11 -- DFT pela matriz, FFT e o espectro da vogal.
% 1) Monta a matriz W_N (W = e^{-j 2 pi / N}) e confere X = W x contra fft.
% 2) Exemplos com N = 4: [1 1 1 1] -> [4 0 0 0]; [1 0 -1 0] -> [0 2 0 2].
% 3) Conta as multiplicacoes: N^2 (matriz) contra (N/2) log2 N (FFT).
% 4) Espectro da vogal "a" sintetica (pitch 130 Hz, G(s) do Capitulo 8).
N = 4; n = 0:N-1;
W4 = exp(-2j*pi*(n')*n/N);
disp(round(W4))
xs = {[1 1 1 1], [1 0 -1 0]};
for i = 1:2
  x = xs{i}(:);
  X = W4*x;
  fprintf('%s -> %s   fft igual: %d\n', mat2str(x'), mat2str(round(real(X'))), ...
          double(max(abs(X - fft(x))) < 1e-9));
end
for N = [1024 2^16 2^20]
  fprintf('N = %d: matriz %.3g mult., FFT %.3g mult.\n', N, N^2, N/2*log2(N));
end

fs = 44100; t = (0:fs-1)/fs;
sigma = 575; wd = 4587;
g = exp(-sigma*t).*sin(wd*t);
pulsos = zeros(size(t)); pulsos(round((0:1/130:1-1/fs)*fs) + 1) = 1;
vogal = conv(pulsos, g); vogal = vogal(1:numel(t));
janela = 0.5 - 0.5*cos(2*pi*(0:fs-1)/(fs-1));     % Hann
X = abs(fft(vogal.*janela)); X = X(1:fs/2+1);
f = (0:fs/2)*fs/numel(vogal);
[~, i] = max(X);
fprintf('resolucao: %.2f Hz; harmonica mais forte em %.0f Hz\n', fs/numel(vogal), f(i));
% plot(f, 20*log10(X/max(X))); xlim([0 3000])
