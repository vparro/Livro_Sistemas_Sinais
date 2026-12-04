% Capitulo 16 -- Classificando sinais: vogais no plano F1 x F2.
% Le o conjunto SIMULADO codigo/dados/vogais/vogais_simuladas.csv (gerado por
% codigo/python/cap16-classificacao/gerar_vogais_simuladas.py): 45 pontos de
% treino e 15 de teste por vogal. Rode a partir da raiz do repositorio.
% No projeto, troque o arquivo pelo conjunto real.
nomes = 'aeiou';
D = dlmread('codigo/dados/vogais/vogais_simuladas.csv', ',', 1, 0);
X = D(:, 1:2);  y = D(:, 3);  tr = D(:, 4) == 1;
Xtr = X(tr, :); ytr = y(tr); Xte = X(~tr, :); yte = y(~tr);

mu = zeros(5, 2);  Sinv = zeros(2, 2, 5);
for k = 1:5
  mu(k, :) = mean(Xtr(ytr == k, :));
  Sinv(:, :, k) = inv(cov(Xtr(ytr == k, :)));
end
disp('Medias de treino (Hz):')
for k = 1:5, fprintf('  /%s/: F1 = %5.0f, F2 = %5.0f\n', nomes(k), mu(k,1), mu(k,2)); end

% Matrizes de distancia: uma linha por ponto, uma coluna por vogal
dE = @(P) cell2mat(arrayfun(@(k) sqrt(sum((P - mu(k,:)).^2, 2)), 1:5, 'UniformOutput', false));
dM = @(P) cell2mat(arrayfun(@(k) sqrt(sum(((P - mu(k,:))*Sinv(:,:,k)).*(P - mu(k,:)), 2)), ...
                            1:5, 'UniformOutput', false));
[~, pE] = min(dE(Xte), [], 2);  [~, pM] = min(dM(Xte), [], 2);
titulos = {'Euclidiana', 'Mahalanobis'};  pred = {pE, pM};
for c = 1:2
  M = zeros(5);
  for n = 1:numel(yte), M(yte(n), pred{c}(n)) = M(yte(n), pred{c}(n)) + 1; end
  fprintf('\n%s: acuracia = %.1f %%\n', titulos{c}, 100*trace(M)/sum(M(:)));
  fprintf('      a    e    i    o    u   prec  revoc  F1\n');
  for k = 1:5
    P = M(k,k)/max(sum(M(:,k)), 1); R = M(k,k)/sum(M(k,:)); F = 2*P*R/(P + R);
    fprintf('  /%s/ %s  %.2f   %.2f  %.2f\n', nomes(k), sprintf('%4d ', M(k,:)), P, R, F);
  end
end

lpc = [756 1098; 565 1857; 334 2301; 590 872; 363 887];   % Capitulo 15
[~, c] = min(dM(lpc), [], 2);
fprintf('\nFormantes do Cap. 15 -> Mahalanobis: %s\n', strjoin(num2cell(nomes(c)), ' '));
P = [430 860];
[~, cE] = min(dE(P)); [~, cM] = min(dM(P));
fprintf('Ponto (430, 860) Hz: euclidiana -> %s ; Mahalanobis -> %s\n', nomes(cE), nomes(cM));
for k = [4 5]
  E = P - mu(k, :);
  fprintf('  /%s/: d_E = %.0f Hz, d_M = %.2f\n', nomes(k), norm(E), sqrt(E*Sinv(:,:,k)*E'));
end

% Suavizacao temporal: voto entre a janela e as duas vizinhas de cada lado
yp = pE;  ys = yp;
for n = 1:numel(yp)
  ys(n) = mode(yp(max(1, n-2):min(end, n+2)));
end
fprintf('\nSequencia por janela (euclidiana): %s\n', nomes(yp));
fprintf('Depois da suavizacao (5 janelas):   %s\n', nomes(ys));
fprintf('Erros: %d -> %d de %d\n', sum(yp ~= yte), sum(ys ~= yte), numel(yte));
