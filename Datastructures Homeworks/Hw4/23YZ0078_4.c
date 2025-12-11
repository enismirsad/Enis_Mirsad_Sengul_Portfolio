#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_TAG_LENGTH 100
#define MAX_STACK_SIZE 100
#define MAX_HTML_LENGTH 1000

typedef struct {
    char tags[MAX_STACK_SIZE][MAX_TAG_LENGTH];
    int top;
} Stack;

void initStack(Stack* stack) {
    stack->top = -1;
}

int isStackEmpty(Stack* stack) {
    return stack->top == -1;
}

int isStackFull(Stack* stack) {
    return stack->top == MAX_STACK_SIZE - 1;
}

void push(Stack* stack, const char* tag) {
    if (!isStackFull(stack)) {
        strcpy(stack->tags[++(stack->top)], tag);
    }
}

char* pop(Stack* stack) {
    if (!isStackEmpty(stack)) {
        return stack->tags[(stack->top)--];
    }
    return NULL;
}

char* peek(Stack* stack) {
    if (!isStackEmpty(stack)) {
        return stack->tags[stack->top];
    }
    return NULL;
}

int isOpeningTag(const char* tag) {
    return tag[1] != '/';
}

int isMatchingPair(const char* openingTag, const char* closingTag) {
    return strcmp(openingTag + 1, closingTag + 2) == 0;
}

void checkHTMLCode(const char* htmlCode) {
    Stack stack;
    initStack(&stack);
    
    char tag[MAX_TAG_LENGTH];
    const char* ptr = htmlCode;
    
    while (*ptr) {
        if (*ptr == '<') {
            const char* end = strchr(ptr, '>');
            if (!end) break;
            
            size_t len = end - ptr + 1;
            strncpy(tag, ptr, len);
            tag[len] = '\0';
            
            if (isOpeningTag(tag)) {
                push(&stack, tag);
            } else {
                if (isStackEmpty(&stack)) {
                    printf("error %s\n", tag);
                    return;
                }
                
                char* lastTag = pop(&stack);
                if (!isMatchingPair(lastTag, tag)) {
                    printf("error %s\n", tag);
                    return;
                }
            }
            
            ptr = end;
        }
        ptr++;
    }
    
    if (!isStackEmpty(&stack)) {
        printf("error %s\n", pop(&stack));
    } else {
        printf("correct\n");
    }
}

int main() {
    char htmlCode[MAX_HTML_LENGTH];
    fgets(htmlCode, MAX_HTML_LENGTH, stdin);
    
    checkHTMLCode(htmlCode);
    return 0;
}
