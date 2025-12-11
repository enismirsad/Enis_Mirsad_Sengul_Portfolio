#include <stdio.h>
#include <stdlib.h>
#include <string.h>


typedef struct {
    char name[50];
    int priority;
} CallLogEntry;


typedef struct {
    CallLogEntry entries[100];
    int size;
} PriorityQueue;


int compare(const void *a, const void *b) {
    CallLogEntry *entryA = (CallLogEntry *)a;
    CallLogEntry *entryB = (CallLogEntry *)b;


    if (entryA->priority != entryB->priority) {
        return entryA->priority - entryB->priority;
    }

    return strcmp(entryA->name, entryB->name);
}

int getPriority(char *name) {
    if (strcmp(name, "Annem") == 0 || strcmp(name, "Babam") == 0 || strcmp(name, "Kardesim") == 0) {
        return 1;
    }
    if (strcmp(name, "Amcam") == 0 || strcmp(name, "Teyzem") == 0 || strcmp(name, "Dayim") == 0 || strcmp(name, "Halam") == 0) {
        return 2;
    }
    if (strcmp(name, "Isyeri") == 0 || strcmp(name, "Okul") == 0) {
        return 3;
    }
    if (strcmp(name, "Arkadasim1") == 0 || strcmp(name, "Arkadasim2") == 0 || strcmp(name, "Arkadasim3") == 0 || 
        strcmp(name, "Arkadasim4") == 0 || strcmp(name, "Arkadasim5") == 0) {
        return 4;
    }
    if (strcmp(name, "Banka") == 0 || strcmp(name, "Kargo") == 0) {
        return 5;
    }
    if (strcmp(name, "Reklam") == 0) {
        return 6;
    }
    return 7; 
}


void addCall(PriorityQueue *queue, char *name) {
    strcpy(queue->entries[queue->size].name, name);
    queue->entries[queue->size].priority = getPriority(name);
    queue->size++;
}


void displayCallLog(PriorityQueue *queue) {

    qsort(queue->entries, queue->size, sizeof(CallLogEntry), compare);
    int i;
	for (i = 0; i < queue->size; i++) {
        printf("%s\n", queue->entries[i].name);
    }
}

int main() {
    PriorityQueue callLog;
    callLog.size = 0;

    char name[50];


    while (1) {
        scanf("%s", name);
        if (strcmp(name, "-1") == 0) {
            break;
        }
        addCall(&callLog, name);
    }

 
    displayCallLog(&callLog);

    return 0;
}

