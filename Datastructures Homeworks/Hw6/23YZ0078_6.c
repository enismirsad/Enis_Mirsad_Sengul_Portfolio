#include <stdio.h>
#include <stdlib.h>

struct Node {
    int student_id;
    int grade;
    struct Node *left, *right;
};

struct Node* newNode(int student_id, int grade) {
    struct Node* node = (struct Node*)malloc(sizeof(struct Node));
    node->student_id = student_id;
    node->grade = grade;
    node->left = node->right = NULL;
    return node;
}

struct Node* insert(struct Node* root, int student_id, int grade) {
    if (root == NULL) {
        return newNode(student_id, grade);
    }

    if (grade < root->grade) {
        root->left = insert(root->left, student_id, grade);
    } else if (grade > root->grade) {
        root->right = insert(root->right, student_id, grade);
    }

    return root;
}

void inOrder(struct Node* root) {
    if (root != NULL) {
        inOrder(root->left);
        printf("%d %d\n", root->student_id, root->grade);
        inOrder(root->right);
    }
}

void printTree(struct Node* root, struct Node* parent, char* position) {
    if (root != NULL) {
        printf("%d %d", root->student_id, root->grade);
        if (parent != NULL) {
            printf(" (%d %s)", parent->grade, position);
        }
        printf("\n");
        printTree(root->left, root, "L");
        printTree(root->right, root, "R");
    }
}

int main() {
    struct Node* root = NULL;
    int student_id, grade;

    while (1) {
        scanf("%d", &student_id);
        if (student_id == -1) break;
        scanf("%d", &grade);
        root = insert(root, student_id, grade);
    }

    inOrder(root);

    printTree(root, NULL, "");

    return 0;
}

