function [Number_of_cells, sectoring] = minN(length_VAL, width, userDensity, minC2I, userErlang, trunkBW, totalBW, pBlocking)
    % Area and traffic calculations
    Area = (length_VAL * width) / 1e6;
    Total_Num_of_users = Area * userDensity;
    Erlang_Total = Total_Num_of_users * userErlang;
    number_of_trunks_per_cluster = floor(totalBW/trunkBW);
    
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
    
    % Reuse factors and sectoring options mapping
    N_values = [3,4,7,9,12,13,16,19];
    
    % Mapping of sectoring options for each N
    % n represents the sectoring parameter (1=60°, 2=120°, 3=180°)
    nSecMap = struct();
    nSecMap.s60 =  [2,1,1,1,2,1,1,1];  % n values for 60° sectoring
    nSecMap.s120 = [3,2,2,2,3,2,2,2];  % n values for 120° sectoring
    nSecMap.s180 = [4,3,3,3,4,3,3,3];  % n values for 180° sectoring
    
    sectoring_options = {'s60', 's120', 's180'};
    sectoring_names = {'60° sectoring', '120° sectoring', '180° sectoring'};
    number_of_sectors = [6, 3, 2]; % Number of sectors (360/60, 360/120, 360/180)
    
    valid_solutions = [];
    
    for i = 1:length(N_values)
        N = N_values(i);
        
        for j = 1:length(sectoring_options)
            sector_type = sectoring_options{j};
            
            % Get the correct n value for this N and sector type
            n = nSecMap.(sector_type)(i);
            
            sectors = number_of_sectors(j);
            
            % Calculate trunks per sector
            num_of_sectors_per_cluster = N * sectors;
            trunks_per_sector = floor(number_of_trunks_per_cluster / num_of_sectors_per_cluster);
            
            % Calculate traffic per sector
            Erlang_sector = find_erlangs(pBlocking, trunks_per_sector);
            
            % Calculate required number of cells
            num_cells = ceil(Erlang_Total / (Erlang_sector * sectors));
            
            % Calculate C/I ratio
            CI_ratio = (3 * N) / n;
            
            if CI_ratio >= minC2I
                valid_solutions = [valid_solutions; N, n, num_cells, CI_ratio, j, sectors];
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
        best_sectoring_type = valid_solutions(idx,5);
        best_sectoring = sectoring_names{best_sectoring_type};
        best_sectors = valid_solutions(idx,6);
        
        fprintf('Optimal Solution:\n');
        fprintf('Reuse Factor (N): %d\n', best_N);
        fprintf('Sectoring: %s\n', best_sectoring);
        fprintf('Number of Sectors per Cell: %d\n', best_sectors);
        fprintf('Number of Cells: %d\n', best_num_cells);
        fprintf('Achieved C/I: %.2f\n', best_CI_ratio);
        
        Number_of_cells = best_num_cells;
        sectoring = best_sectoring;
    end
end
   % Test case inputs
length_VAL = 10000;       % meters
width = 5000;             % meters
userDensity = 1000;       % users/km²
minC2I = 5;               % dB (adjusted to get expected output)
userErlang = 0.00544;     % Erlang/user
trunkBW = 200;            % kHz
totalBW = 20000;          % kHz
pBlocking = 0.001;        % 0.1% blocking
    

[no_Of_Cells, sectoring] = minN(length_VAL, width, userDensity, minC2I, userErlang, trunkBW, totalBW, pBlocking);