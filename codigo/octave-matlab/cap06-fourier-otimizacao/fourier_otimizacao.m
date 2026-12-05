% Capitulo "Fourier como otimizacao" -- a serie de Fourier construida como
% um problema de minimizacao, passo a passo (slides Base ortogonal).
% Onda quadrada par g(t), periodo 2*pi: +1 em |t| < pi/2, -1 no resto.
% 1) Area1(c1) = int (g - c1 cos t)^2 dt: busca numerica e solucao analitica.
% 2) Residuos: c2 (cos 2t) e c3 (cos 3t), um de cada vez.
% 3) Por que n inteiro: f(n) = int cos(t) cos(nt) dt se anula para n inteiro ~= 1.
% 4) A paisagem do erro com duas variaveis: base ortogonal (cos t, cos 3t)
%    e nao ortogonal (cos t, cos 1.5t); descida coordenada nas duas.
N = 200000;  dt = 2*pi/N;
t = -pi + ((0:N-1) + 0.5)*dt;                 % ponto medio
g = 2*(abs(t) < pi/2) - 1;
integ = @(y) sum(y)*dt;
z = @(x) round(x*1e4)/1e4 + 0;            % evita o "-0.0000"

% 1) um coeficiente: busca numerica numa grade e solucao analitica
cs = 0:0.01:2.5;  A1 = zeros(size(cs));
for k = 1:numel(cs), A1(k) = integ((g - cs(k)*cos(t)).^2); end
[~, i] = min(A1);
c1 = integ(g.*cos(t))/integ(cos(t).^2);  E1 = integ((g - c1*cos(t)).^2);
fprintf('Busca na grade: c1 = %.2f;  projecao: c1 = %.4f (4/pi = %.4f)\n', cs(i), c1, 4/pi);
fprintf('Area1(c1) = %.4f  (2*pi - 16/pi = %.4f), %.1f %% da energia\n', ...
        E1, 2*pi - 16/pi, 100*E1/integ(g.^2));

% 2) residuos, um termo de cada vez
e1 = g - c1*cos(t);
c2 = integ(e1.*cos(2*t))/integ(cos(2*t).^2);  e2 = e1 - c2*cos(2*t);
c3 = integ(e2.*cos(3*t))/integ(cos(3*t).^2);  e3 = e2 - c3*cos(3*t);
fprintf('c2 = %+.4f;  c3 = %+.4f (-c1/3 = %+.4f)\n', z(c2), c3, -c1/3);
fprintf('Area3 = %.4f, %.1f %% da energia\n', integ(e3.^2), 100*integ(e3.^2)/integ(g.^2));
ck = zeros(1, 9);
for k = 1:9, ck(k) = integ(g.*cos(k*t))/pi; end
fprintf('c1..c9 = %s\n', strtrim(sprintf('%+.4f ', z(ck))));

% 3) por que inteiros
f = @(n) integ(cos(t).*cos(n*t));
fprintf('f(n) = int cos t cos nt dt: f(1) = %+.4f, f(1.5) = %+.4f, f(2) = %+.4f, f(2.5) = %+.4f, f(3) = %+.4f\n', ...
        z(f(1)), z(f(1.5)), z(f(2)), z(f(2.5)), z(f(3)));

% 4) paisagem com duas variaveis e descida coordenada (um coeficiente por vez)
nomes = {'cos 3t', 'cos 1.5t'};  bases = {cos(3*t), cos(1.5*t)};
for q = 1:2
  x1 = cos(t);  x2 = bases{q};
  G = [integ(x1.*x1), integ(x1.*x2); integ(x1.*x2), integ(x2.*x2)];
  b = [integ(g.*x1); integ(g.*x2)];
  c = [0; 0];  cam = zeros(2, 4);
  for k = 1:4
    i = mod(k-1, 2) + 1;  j = 3 - i;
    c(i) = (b(i) - G(i,j)*c(j))/G(i,i);       % minimiza so em c_i
    cam(:, k) = c;
  end
  ot = G\b;
  passos = sprintf('(%+.2f,%+.2f) -> ', cam);
  fprintf('Base (cos t, %s): <x1,x2> = %+.4f; otimo = (%+.4f, %+.4f); caminho c1,c2: %s\n', ...
          nomes{q}, z(G(1,2)), ot(1), ot(2), passos(1:end-4));
end
