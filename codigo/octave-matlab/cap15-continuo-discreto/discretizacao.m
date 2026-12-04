% Capitulo 12 -- Do continuo ao discreto: Euler, Tustin e invariancia.
% 1) Polos de 1/(s^2+3s+2) com T = 0,1 s: z = e^{pT}.
% 2) RC passa-baixas (tau = 1 ms) a fs = 8 kHz pelos tres metodos.
% 3) Oscilador de 100 Hz a fs = 4 kHz: Euler diverge, Tustin desafina
%    um pouco, a equivalencia de polos acerta a frequencia.
T = 0.1;
fprintf('polos de 1/(s^2+3s+2), T = 0,1: %.4f %.4f\n', exp([-1 -2]*T));

tau = 1e-3; fs = 8000; T = 1/fs;
w = 2*pi*1000; z = exp(1j*w*T);
a = T/tau; k = 2*tau/T; p = exp(-T/tau);
H = [1/(1j*w*tau + 1), ...                        % continuo
     a/z/(1 - (1 - a)/z), ...                     % Euler
     (1 + 1/z)/((1 + k) + (1 - k)/z), ...         % Tustin
     a/(1 - p/z)];                                % invariancia ao impulso
nomes = {'continuo', 'Euler', 'Tustin', 'invariancia'};
for i = 1:4
  fprintf('RC em 1 kHz, %-11s: |H| = %.4f\n', nomes{i}, abs(H(i)));
end

f0 = 100; fs = 4000; T = 1/fs; w0 = 2*pi*f0;
z_euler = 1 + 1j*w0*T;
fprintf('Euler: |z| = %.5f; em 1 s a amplitude multiplica por %.2e\n', ...
        abs(z_euler), abs(z_euler)^fs);
fprintf('Tustin: |z| = 1, f = %.2f Hz\n', 2*atan(w0*T/2)/(2*pi)*fs);
fprintf('polos equivalentes: f = %.2f Hz\n', w0*T/(2*pi)*fs);
