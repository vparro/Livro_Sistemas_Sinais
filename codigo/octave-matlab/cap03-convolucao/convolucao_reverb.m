% Capitulo 3 -- Convolucao e reverberacao.
% 1) Convolucao discreta pela definicao (laco duplo) comparada com conv.
% 2) Uma "sala" sintetica: resposta ao impulso h[n] = ruido com envelope
%    que decai 60 dB em 1,2 s (RT60). A vogal "a" do Capitulo 8 e convoluida
%    com a sala e gravada em .wav.
x = [1 2 1]; h = [1 0.5];
y = zeros(1, numel(x) + numel(h) - 1);
for n = 1:numel(y)
  for k = 1:numel(x)
    if n-k+1 >= 1 && n-k+1 <= numel(h)
      y(n) = y(n) + x(k)*h(n-k+1);
    end
  end
end
fprintf('laco: %s   conv: %s\n', mat2str(y), mat2str(conv(x, h)));

fs = 44100; t = 0:1/fs:1-1/fs;
sigma = 575; wd = 4587;
g = exp(-sigma*t).*sin(wd*t);
pulsos = zeros(size(t)); pulsos(round((0:1/130:1-1/fs)*fs) + 1) = 1;
vogal = conv(pulsos, g); vogal = vogal(1:numel(t));

RT60 = 1.2; tr = 0:1/fs:1.5-1/fs;
sala = randn(size(tr)).*10.^(-3*tr/RT60);   % -60 dB em RT60
sala(1) = 20;                               % som direto
molhada = conv(vogal, sala);
molhada = 0.8*molhada/max(abs(molhada));
audiowrite('vogal_na_sala.wav', molhada, fs);   % sound(molhada, fs)
fprintf('vogal: %d amostras; sala: %d; saida: %d = soma - 1\n', ...
        numel(vogal), numel(sala), numel(molhada));
