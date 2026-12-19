/**
 * @param {number} numRows
 * @return {number[][]}
 */
var generate = function(numRows) {
    if(numRows === 0) return null;
    if(numRows === 1) return [[1]];

    let columnaPrev = generate(numRows - 1);
    let nuevaColumna = new Array(numRows).fill(1);

    for(let i = 1; i < numRows - 1; i++){
        nuevaColumna[i] = columnaPrev[numRows - 2][i - 1] + columnaPrev[numRows - 2][i]
    }
    columnaPrev.push(nuevaColumna);
    return columnaPrev;
};