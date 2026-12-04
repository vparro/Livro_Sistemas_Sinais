% Capitulo 14 -- Filtros IIR, osciladores e controle.
% 1) Filtro notch de 60 Hz a fs = 8 kHz (zeros no circulo, polos com r = 0,99):
%    remove o zumbido da rede de uma vogal sintetica.
% 2) Controle: planta instavel 1/(s-1) discretizada com segurador (T = 0,1 s)
%    e controlador proporcional K. Polo em malha fechada e faixa de K estavel.
fs = 8000; f0 = 60; r = 0.99;
W0 = 2*pi*f0/fs;
b = [1, -2*cos(W0), 1];
a = [1, -2*r*cos(W0), r^2];
for f = [0 60 120 730]
  z = exp(1j*2*pi*f/fs);
  H = polyval(b, z)/polyval(a, z);
  fprintf('notch: |H| em %5.0f Hz = %.4f\n', f, abs(H));
end
fprintf('largura do notch (-3 dB) ~ %.0f Hz\n', (1-r)*fs/pi);

t = (0:fs-1)/fs;
tp = mod(t, 1/130);
vogal = exp(-575*tp).*sin(4587*tp);              % pulsos a 130 Hz
zumbido = 0.5*sin(2*pi*60*t);
y = filter(b, a, vogal + zumbido);
resto = y(4001:end) - filter(b, a, vogal)(4001:end);
fprintf('zumbido: amplitude 0,5 antes, %.1e depois\n', max(abs(resto)));

T = 0.1; p = exp(T); g = exp(T) - 1;              % G(z) = (e^T - 1)/(z - e^T)
fprintf('planta discreta: polo %.4f; estavel para 1 < K < %.2f\n', p, (p+1)/g);
for K = [0.5 2 10 19 21]
  zc = p - K*g;
  if abs(zc) < 1
    fprintf('K = %4.1f: polo z = %+.3f, estavel, y final = %.3f\n', K, zc, K*g/(1-zc));
  else
    fprintf('K = %4.1f: polo z = %+.3f, instavel\n', K, zc);
  end
end
