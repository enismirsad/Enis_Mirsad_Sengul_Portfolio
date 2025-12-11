#include <stdio.h>
#include <string.h>

#define SIZE 15

void printGrid(char grid[SIZE][SIZE], int found, int startX, int startY, int dirX, int dirY, int wordLen) {
    int i, j, k;
    for (i = 0; i < SIZE; ++i) {
        for (j = 0; j < SIZE; ++j) {
            int inWord = 0;
            for (k = 0; k < wordLen; ++k) {
                if (i == startX + dirX * k && j == startY + dirY * k) {
                    inWord = 1;
                    break;
                }
            }
            if (found && inWord) {
                printf("%c ", grid[i][j]);
            } else {
                printf("* ");
            }
        }
        printf("\n");
    }
}

int searchWord(char grid[SIZE][SIZE], char *word, int *startX, int *startY, int *dirX, int *dirY) {
    int len = strlen(word);
    int i, j, k;
    int directions[8][2] = {
        {0, 1}, {0, -1}, {1, 0}, {-1, 0}, {1, 1}, {1, -1}, {-1, 1}, {-1, -1}
    };
    int d, dx, dy, valid, x, y;

    for (i = 0; i < SIZE; ++i) {
        for (j = 0; j < SIZE; ++j) {
            for (d = 0; d < 8; ++d) {
                dx = directions[d][0];
                dy = directions[d][1];

                // Check the word in the normal direction
                valid = 1;
                for (k = 0; k < len; ++k) {
                    x = i + k * dx;
                    y = j + k * dy;
                    if (x < 0 || x >= SIZE || y < 0 || y >= SIZE || grid[x][y] != word[k]) {
                        valid = 0;
                        break;
                    }
                }
                if (valid) {
                    *startX = i;
                    *startY = j;
                    *dirX = dx;
                    *dirY = dy;
                    return 1;
                }

                // Check the word in the reverse direction
                valid = 1;
                for (k = 0; k < len; ++k) {
                    x = i + k * dx;
                    y = j + k * dy;
                    if (x < 0 || x >= SIZE || y < 0 || y >= SIZE || grid[x][y] != word[len - k - 1]) {
                        valid = 0;
                        break;
                    }
                }
                if (valid) {
                    *startX = i;
                    *startY = j;
                    *dirX = dx;
                    *dirY = dy;
                    return 1;
                }
            }
        }
    }
    return 0;
}

int main() {
    char grid[SIZE][SIZE];
    char line[256];
    char word[SIZE];
    int startX, startY, dirX, dirY;
    int i, j;

    
    
    for (i = 0; i < SIZE; ++i) {
        fgets(line, sizeof(line), stdin);
        for (j = 0; j < SIZE; ++j) {
            grid[i][j] = line[j * 2];  // Assuming characters are space-separated
        }
    }

   
    scanf("%s", word);

    if (searchWord(grid, word, &startX, &startY, &dirX, &dirY)) {
        printGrid(grid, 1, startX, startY, dirX, dirY, strlen(word));
    } else {
        printGrid(grid, 0, startX, startY, dirX, dirY, strlen(word));
    }

    return 0;
}

