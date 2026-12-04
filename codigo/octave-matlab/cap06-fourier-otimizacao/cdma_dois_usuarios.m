% cdma_dois_usuarios.m -- Capitulo 4, Sinais como vetores
% Dois usuarios transmitem ao mesmo tempo, na mesma frequencia,
% cada um com um codigo de 8 chips ortogonal ao do outro.
% O receptor separa os dois projetando o sinal recebido em cada codigo.
% Roda no GNU Octave e no MATLAB.

w1 = [1 -1  1 -1  1 -1  1 -1];        % codigo do usuario 1
w2 = [1  1 -1 -1  1  1 -1 -1];        % codigo do usuario 2
fprintf('produto escalar w1.w2 = %d (ortogonais)\n', w1*w2');

bits1 = [1 0 1 1];                    % mensagem do usuario 1
bits2 = [0 0 1 0];                    % mensagem do usuario 2
s1 = 2*bits1 - 1;                     % 1 -> +1, 0 -> -1
s2 = 2*bits2 - 1;

% cada bit vira 8 chips: simbolo vezes o codigo
tx = kron(s1, w1) + kron(s2, w2);     % os dois somados no ar
rx = tx + 0.8*randn(size(tx));        % canal com ruido

% receptor: projecao c = <r, w> / <w, w>, bloco a bloco
R  = reshape(rx, 8, []);              % uma coluna por bit
c1 = (w1*R) / (w1*w1');
c2 = (w2*R) / (w2*w2');
fprintf('usuario 1: c = %s -> bits %s\n', mat2str(c1, 2), mat2str(double(c1 > 0)));
fprintf('usuario 2: c = %s -> bits %s\n', mat2str(c2, 2), mat2str(double(c2 > 0)));
