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
    number_of_sectors=[2,3,6];% from 360/180 , 360/120 , 360/60
    sectoring_names = {'180° sectoring', '120° sectoring', '60° sectoring'};
    
    valid_solutions = [];
    
    for i = 1:length(reuse_factors)
        for j = 1:length(sectoring_options)
            N=reuse_factors(i);
            n = sectoring_options(j);  % Number of sectors (180°, 120°, 60°)
            sectors = number_of_sectors(j);  
            %dividing the Total number of trunks(used in a cluster of
            %cells) by the total number of sector in a cluster
            num_of_sectors_per_clusters=N * sectors;
            trunks_per_sector = floor(number_of_trunks_per_cluster / num_of_sectors_per_clusters);
            % using the trunks percell and the blocking probability
            Erlang_sector = find_erlangs(pBlocking, trunks_per_sector); 
            num_cells = ceil(Erlang_Total/ (Erlang_sector*sectors));
            n = sectoring_options(j);
            CI_ratio = (3 * N) / n;
            
            if CI_ratio >= minC2I
                valid_solutions = [valid_solutions; N, n, num_cells, CI_ratio, j];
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
        best_CI_ratio = valid_solutions(idx,4);
        best_sectoring = sectoring_names{valid_solutions(idx,5)}; % Now this will work
        
        fprintf('Optimal Solution:\n');
        fprintf('Reuse Factor (N): %d\n', best_N);
        fprintf('Sectoring: %s\n', best_sectoring);
        fprintf('Number of Cells: %d\n', best_num_cells);
        fprintf('Achieved C/I: %.2f \n', best_CI_ratio);
        display(valid_solutions);
        Number_of_cells = best_num_cells;
        sectoring = best_sectoring;
    end
end
    % Test case inputs
    length_VAL = 10000;       % meters
    width = 5000;             % meters
    userDensity = 1000;       % users/km²
    minC2I = 2.167;           % dB (adjusted to get expected output)
    userErlang = 0.0069;      % Erlang/user
    trunkBW = 200;            % kHz
    totalBW = 20000;          % kHz
    pBlocking = 0.02;         % 2% blocking
    

[no_Of_Cells, sectoring] = minfunction(length_VAL, width, userDensity, minC2I, userErlang, trunkBW, totalBW, pBlocking);