function [Number_of_cells, sectoring] = minfunction(length_VAL, width, userDensity, minC2I, userErlang, trunkBW, totalBW, pBlocking)
    % Area and traffic calculations
    Area = (length_VAL * width) / 1e6;
    Total_Num_of_users = Area * userDensity;
    Erlang_Total = Total_Num_of_users * userErlang 
    number_of_trunks_per_cluster = floor(totalBW/trunkBW)
    
    % Erlang B function
    function Pb = erlang_b(A, N)
        numerator = (A^N)/factorial(N);
        denominator = 0;
        for k = 0:N
            denominator = denominator + (A^k)/factorial(k);
        end
        Pb = numerator/denominator;
    end
    
    % Stable inverse Erlang B (bisection method)
    function A = find_erlangs(Pb, N)
          % Initial bounds for search
    A_low = 0;
    A_high = N * 10;
    
    % Tolerance for convergence
    tol = 1e-6;
    
    while A_high - A_low > tol
        A_mid = (A_low + A_high) / 2;
        B_mid = erlang_b(A_mid, N);
        if B_mid < Pb
            A_low = A_mid;
        else
            A_high = A_mid;
        end
    end
    A = (A_low + A_high) / 2;
    end
    
    % Reuse and sectoring options
    reuse_factors = [3, 4, 7, 9,12,13];
    sectoring_options = [3, 2, 1]; % 180°=3, 120°=2, 60°=1
    sectoring_names = {'180° sectoring', '120° sectoring', '60° sectoring'};
    
    valid_solutions = [];
    
    for N = reuse_factors
        trunks_per_cell = floor(number_of_trunks_per_cluster / N)%by dividing the Total number of trunks(used in a cluster as it is reused) by the Reuse factro number of cells that share the trunks/channels
        if trunks_per_cell < 1
            continue;  % Skip impossible cases
        end
        Erlang_cell = find_erlangs(pBlocking, trunks_per_cell);% using teh trunks percell and teh blocking probability 
        num_cells = ceil(Erlang_Total/ Erlang_cell)
        
        for i = 1:length(sectoring_options)
            n = sectoring_options(i);
            CI_ratio = (3 * N) / n;
            CI_dB = 10 * log10(CI_ratio);
            
            if CI_ratio >= minC2I
                valid_solutions = [valid_solutions; N, n, num_cells, CI_ratio, i];
            end
        end
    end
    
    if isempty(valid_solutions)
        error('No valid solution found');
    else
        [~, idx] = min(valid_solutions(:,3));  % Find minimal cell count
        best_N = valid_solutions(idx,1);
        best_n = valid_solutions(idx,2);
        best_num_cells = valid_solutions(idx,3);
        best_CI_dB = valid_solutions(idx,4);
        best_sectoring = sectoring_names{valid_solutions(idx,5)};
        
        fprintf('Optimal Solution:\n');
        fprintf('Reuse Factor (N): %d\n', best_N);
        fprintf('Sectoring: %s\n', best_sectoring);
        fprintf('Number of Cells: %d\n', best_num_cells);
        fprintf('Achieved C/I: %.2f dB\n', best_CI_dB);
        display (valid_solutions)
        Number_of_cells = best_num_cells;
        sectoring = best_sectoring;
    end
end
% Realistic inputs for ~27 cells:
length_VAL = 5000;       
width = 5000;             
userDensity = 1000;     % users/km² (urban density)
userErlang = 0.0069;    % Typical voice traffic
totalBW = 20000;       % kHz
trunkBW = 200;         % kHz
pBlocking = 0.02;      % 2% blocking
minC2I = 10;           % dB



[no_Of_Cells, sectoring] = minfunction(length_VAL, width, userDensity, minC2I, userErlang, trunkBW, totalBW, pBlocking);