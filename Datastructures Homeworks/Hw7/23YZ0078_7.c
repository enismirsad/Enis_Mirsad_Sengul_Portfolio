#include <stdio.h>
#include <stdlib.h>


struct Node {
    int key;
    struct Node *left;
    struct Node *right;
    int height;
};


int height(struct Node *N) {
    if (N == NULL)
        return 0;
    return N->height;
}


int max(int a, int b) {
    if (a > b) {
        return a;
    } else {
        return b;
    }
}


struct Node* newNode(int key) {
    struct Node* node = (struct Node*)malloc(sizeof(struct Node));
    node->key = key;
    node->left = NULL;
    node->right = NULL;
    node->height = 1;  
    return(node);
}

struct Node *rightRotate(struct Node *y) {
    struct Node *x = y->left;
    struct Node *T2 = x->right;

    x->right = y;
    y->left = T2;

    y->height = max(height(y->left), height(y->right)) + 1;
    x->height = max(height(x->left), height(x->right)) + 1;


    return x;
}


struct Node *leftRotate(struct Node *x) {
    struct Node *y = x->right;
    struct Node *T2 = y->left;


    y->left = x;
    x->right = T2;

    x->height = max(height(x->left), height(x->right)) + 1;
    y->height = max(height(y->left), height(y->right)) + 1;


    return y;
}


int getBalance(struct Node *N) {
    if (N == NULL)
        return 0;
    return height(N->left) - height(N->right);
}


struct Node* insert(struct Node* node, int key) {

    if (node == NULL)
        return(newNode(key));

    if (key < node->key)
        node->left = insert(node->left, key);
    else if (key > node->key)
        node->right = insert(node->right, key);
    else 
        return node;


    node->height = 1 + max(height(node->left),
                           height(node->right));


    int balance = getBalance(node);


    if (balance > 1 && key < node->left->key)
        return rightRotate(node);

    if (balance < -1 && key > node->right->key)
        return leftRotate(node);

    if (balance > 1 && key > node->left->key) {
        node->left = leftRotate(node->left);
        return rightRotate(node);
    }

    if (balance < -1 && key < node->right->key) {
        node->right = rightRotate(node->right);
        return leftRotate(node);
    }

    return node;
}

void inorder(struct Node *root) {
    if (root != NULL) {
        inorder(root->left);
        printf("%d\n", root->key);
        inorder(root->right);
    }
}

void printLevelOrder(struct Node *root) {
    if (root == NULL)
        return;

    struct Node* currentLevel[100];
    struct Node* nextLevel[100];
    int level = 0, currentSize = 1, nextSize = 0, i;

    currentLevel[0] = root;

    while (currentSize > 0) {
        nextSize = 0;

        for (i = 0; i < currentSize; i++) {
            struct Node *node = currentLevel[i];

            printf("%d ", node->key);
            if (level > 0) {
                printf("(%d %s) ", currentLevel[(i - 1) / 2]->key, node == currentLevel[(i - 1) / 2]->left ? "L" : "R");
            } 
            printf("(%d B) ", getBalance(node));

            if (node->left != NULL) {
                nextLevel[nextSize++] = node->left;
            }

            if (node->right != NULL) {
                nextLevel[nextSize++] = node->right;
            }
        }

        printf("\n");

        currentSize = nextSize;
        for (i = 0; i < nextSize; i++) {
            currentLevel[i] = nextLevel[i];
        }
        level++;
    }
}
int main() {
    struct Node *root = NULL;

    int num;
    while (1) {
        scanf("%d", &num);
        if (num == -1)
            break;
        root = insert(root, num);
    }

    printf("\n");
    inorder(root);

    printf("\n");
    printLevelOrder(root);

    return 0;
}


