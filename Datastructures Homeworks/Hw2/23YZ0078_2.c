#include <stdio.h>
#include <stdlib.h>

#define MAX 100

int grid[MAX][MAX];
int visited[MAX][MAX];
int directions[8][2] = {
    {-1, -1}, {-1, 0}, {-1, 1},
    {0, -1}, {0, 1},
    {1, -1}, {1, 0}, {1, 1}
};

void dfs(int x, int y, int rows, int cols, int *count) {
    visited[x][y] = 1;
    (*count)++;

    int i;
    for (i = 0; i < 8; i++) {
        int newX = x + directions[i][0];
        int newY = y + directions[i][1];

        if (newX >= 0 && newX < rows && newY >= 0 && newY < cols && grid[newX][newY] == 1 && !visited[newX][newY]) {
            dfs(newX, newY, rows, cols, count);
        }
    }
}

int compare(const void *a, const void *b) {
    return (*(int *)a - *(int *)b);
}

int main() {
    int rows, cols;
    
    scanf("%d %d", &rows, &cols);

    int i, j;
    for (i = 0; i < rows; i++) {
        for (j = 0; j < cols; j++) {
            grid[i][j] = 0;
            visited[i][j] = 0;
        }
    }

    int x, y;
    
    while (1) {
        scanf("%d", &x);
        if (x == -1) break;
        scanf("%d", &y);
        if (x >= 0 && x < rows && y >= 0 && y < cols) {
            grid[x][y] = 1;
        }
    }

    int blobSizes[MAX];
    int blobCount = 0;

    for (i = 0; i < rows; i++) {
        for (j = 0; j < cols; j++) {
            if (grid[i][j] == 1 && !visited[i][j]) {
                int count = 0;
                dfs(i, j, rows, cols, &count);
                blobSizes[blobCount++] = count;
            }
        }
    }

    qsort(blobSizes, blobCount, sizeof(int), compare);

    printf("%d ", blobCount);
    for (i = 0; i < blobCount; i++) {
        printf("%d ", blobSizes[i]);
    }

    return 0;
}

