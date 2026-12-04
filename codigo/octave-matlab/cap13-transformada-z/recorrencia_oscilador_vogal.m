% Capitulo 10 -- A transformada Z como memoria do computador.
% 1) Oscilador digital de 60 Hz com fs = 600 Hz: a recorrencia
%    y[k] = 2 cos(W) y[k-1] - y[k-2] reproduz cos(W k) usando so duas memorias.
% 2) A vogal "a" do Capitulo 8 no sistema embarcado (T = 68,5 us):
%    polos z = e^{sT}, recorrencia de segunda ordem e comparacao com T h(kT).

% 1) oscilador de 60 Hz
fs = 600; f = 60;
W = 2*pi*f/fs;                           % pi/5 rad/amostra
y = zeros(1, 40); y(1) = 1; y(2) = cos(W);   % condicoes iniciais (indice 1 = k 0)
for k = 3:numel(y)
  y(k) = 2*cos(W)*y(k-1) - y(k-2);       % duas posicoes de memoria
end
fprintf('oscilador: 2cos(W) = %.4f, erro max = %.1e\n', ...
        2*cos(W), max(abs(y - cos(W*(0:39)))));

% 2) vogal "a": G(s) = 13077/(s^2 + 1150 s + 2,137e7)
num = 13077; den = [1 1150 2.137e7];
p = roots(den); sigma = -real(p(1)); wd = abs(imag(p(1)));
T = 68.5e-6;
r = exp(-sigma*T); Om = wd*T;            % z = e^{sT} = r e^{j Om}
a1 = 2*r*cos(Om); a2 = r^2;
b1 = T*num/wd*r*sin(Om);                 % invariancia ao impulso
fprintf('vogal: fs = %.0f Hz, r = %.4f, Om = %.4f rad (pi/%.1f)\n', ...
        1/T, r, Om, pi/Om);
fprintf('y[k] = %.4f y[k-1] - %.4f y[k-2] + %.3e x[k-1]\n', a1, a2, b1);

k = 0:199;
x = [1 zeros(1, 199)];
g = filter([0 b1], [1 -a1 a2], x);       % a mesma recorrencia, via filter
h = T*num/wd*exp(-sigma*k*T).*sin(wd*k*T);
fprintf('erro max entre g[k] e T h(kT): %.1e\n', max(abs(g - h)));
