
function C = multR(A,B);
if size(A)(1)>1;
    [A11,A12,A21,A22] = split(A);
    [B11,B12,B21,B22] = split(B);
    C11 = multR(A11,B11)+multR(A12,B21);
    C12 = multR(A11,B12)+multR(A12,B22);
    C21 = multR(A21,B11)+multR(A22,B21);
    C22 = multR(A21,B12)+multR(A22,B22);
    C = [C11,C12;C21,C22];
else C = A*B;
end
