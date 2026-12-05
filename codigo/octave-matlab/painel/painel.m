% Painel-assinatura: o mesmo sistema em seis vistas.
% Dado H(s) = num(s)/den(s) (polos distintos), calcula h(t), |H(jw)|,
% polos no plano s e H(z) por invariancia ao impulso, h[n] = T h(nT).
% Escolha o caso abaixo: 'rc', 'rlc' ou 'rlc1hz'.
caso = 'rlc';
switch caso
  case 'rc',     num = 1;     den = [1 1];             T = 0.5;  wmax = 4;
  case 'rlc',    num = 1;     den = [1 1 1];           T = 0.5;  wmax = 3;
  case 'rlc1hz', num = 39.48; den = [1 0.6283 39.48];  T = 0.05; wmax = 12;
end
z  = @(x) round(x*1e4)/1e4 + 0;
cc = @(v) sprintf('(%.4f,%.4f) ', [z(real(v(:)))'; z(imag(v(:)))']);
p = roots(den);
r = polyval(num, p) ./ polyval(polyder(den), p);      % residuos
t = linspace(0, 14, 401);
h = real(sum(r .* exp(p * t), 1));                   % h(t)
wf = linspace(0, wmax, 30001);
Hf = abs(polyval(num, 1j*wf) ./ polyval(den, 1j*wf));
[Hm, i] = max(Hf);
pz = exp(p*T);                                       % polos em z
nz = zeros(1, numel(p)+1);
for k = 1:numel(p)
  termo = [1 0];
  for j = 1:numel(p)
    if j ~= k, termo = conv(termo, [1 -pz(j)]); end
  end
  nz = nz + T*r(k)*[zeros(1, numel(nz)-numel(termo)) termo];
end
nz = real(nz);  nz = nz(find(abs(nz) > 1e-12, 1):end);
n  = 0:4;
hn = T*real(sum(r .* exp(p * n*T), 1));
printf('Caso %s, T = %.4g s\n', caso, T);
printf('polos s: %s\n', strtrim(cc(p)));
printf('residuos: %s\n', strtrim(cc(r)));
printf('pico |H| = %.4f em w = %.4f rad/s\n', z(Hm), z(wf(i)));
printf('polos z: %s  |z| = %.4f\n', strtrim(cc(pz)), z(abs(pz(1))));
printf('zeros z: %s\n', strtrim(cc(roots(nz))));
printf('H(z) num: %s\n', strtrim(sprintf('%+.4f ', z(nz))));
printf('H(z) den: %s\n', strtrim(sprintf('%+.4f ', z(real(poly(pz))))));
printf('h[0..4] = %s\n', strtrim(sprintf('%+.4f ', z(hn))));
