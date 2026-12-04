% Capitulo 1 -- A musica como sinal.
% 1) Sintetiza um La de 440 Hz, x(t) = A cos(2 pi f t + phi), e grava em .wav.
% 2) Calcula a potencia media pelas amostras e compara com A^2/2.
% 3) Gera as 12 notas da escala cromatica a partir de 440 Hz.
% 4) Gera um passeio aleatorio (movimento browniano discreto).
fs = 44100;
t = 0:1/fs:2-1/fs;                        % dois segundos
A = 0.5; f = 440; phi = pi/4;
x = A*cos(2*pi*f*t + phi);
audiowrite('la_440.wav', x, fs);          % sound(x, fs) para ouvir
fprintf('%d amostras; potencia media = %.4f, A^2/2 = %.4f\n', ...
        numel(x), mean(x.^2), A^2/2);

notas = {'La','La#','Si','Do','Do#','Re','Re#','Mi','Fa','Fa#','Sol','Sol#'};
for n = 0:11
  fprintf('%-4s %7.2f Hz\n', notas{n+1}, 440*2^(n/12));
end

passos = 2*(rand(1, 1000) > 0.5) - 1;     % cada passo: +1 ou -1
w = cumsum(passos);                       % posicao = soma dos passos
fprintf('passeio aleatorio: posicao final %d, desvio esperado sqrt(N) = %.1f\n', ...
        w(end), sqrt(1000));
