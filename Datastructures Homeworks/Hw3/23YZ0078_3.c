#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct node {
 char songName[50];
 int songNumber;
 struct node* prev;
 struct node* next;
}songs[8];

void play_song(struct node *start, char fol, int ss){
	int i;
	struct node *ptr;
	ptr = start;
	
	if (fol == 'F'){
		while(ptr != NULL){
			printf("\n%s",ptr->songName);
			for(i=0;i<ss;i++){
				ptr = ptr->next;
			}
		}
	}
	else if(fol == 'L'){
		while(ptr->next != NULL){
			ptr = ptr->next;
		}
		while(ptr != NULL){
			printf("\n%s",ptr->songName);
			for(i=0;i<ss;i++){
				ptr = ptr->prev;
			}
		}
	}
}

int main() {
	int close=0,i=0,number=1,stop;
	int ss;
	char fol;
	struct node *new_node, *ptr, *start;
	char str[50];
	
	while(close < 8){
		gets(str);
		
		
		if(start == NULL){
			new_node = (struct node*)malloc(sizeof(struct node));
			new_node-> prev = NULL;
			strcpy(new_node->songName, str);
			new_node->songNumber=number;
			new_node-> next = NULL;
			start = new_node;
			i++;
			number++;
		}
		else{
			ptr = start;
			new_node = (struct node*)malloc(sizeof(struct node));
			strcpy(new_node->songName, str);
			new_node->songNumber=number;
			while(ptr->next!=NULL)
				ptr = ptr->next;
			ptr->next = new_node;
			new_node->prev=ptr;
			new_node->next=NULL;
			i++;
			number++;
		}	
		close++;
	}
	scanf(" %d",&stop);
	scanf(" %c",&fol);
	scanf(" %d",&ss);
	
	play_song(start,fol,ss);
	
	
	return 0;
}
