/* ------------------------------------------------------------------
/ Advent of code 2026
/ - Day 01
/
/ author: eudaemon
------------------------------------------------------------------- */ 

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <limits.h>

#define MAX_INP_NUM 1000

size_t *read_input(const char *inp_path, size_t *id_arr_len) {
    FILE *fptr = fopen(inp_path, "r");

    if (fptr == NULL) {
        fprintf(stderr, "Unable to open file!\n");
        return NULL;
    }

    char line[256];
    while (fgets(line, sizeof(line), fptr)) (*id_arr_len)++;

    rewind(fptr);

    size_t *id_array = calloc(*id_arr_len, sizeof *id_array);
    if (id_array == NULL) {
        return NULL;
    }

    size_t arr_pos = 0;


    while (fgets(line, sizeof(line), fptr)) {
        size_t cur_id = strtoul(line, NULL, 10);
        id_array[arr_pos++] = cur_id;
    }

    fclose(fptr);
    return id_array;
}

/* ------------------------------------------------------------------
/ part 01
------------------------------------------------------------------- */ 

size_t max_index(size_t *arr, size_t arr_len) {
    size_t max_value = 0, max_idx = 0;

    for (size_t i = 0; i < arr_len; i++) {
        size_t curr_val = arr[i];
        if (curr_val > max_value) {
            max_value = curr_val;
            max_idx = i;
        }
    }

    return max_idx;
}

size_t part01(size_t *part_array, size_t part_len) {
    
    size_t *id_counter = calloc(MAX_INP_NUM, sizeof *id_counter);
    if (id_counter == NULL) {
        return 0;
    }

    for (size_t i = 0; i < part_len; i++) {
        size_t cur_id = part_array[i];
        id_counter[cur_id]++;
    }

    size_t res = 1;
    for (size_t j = 0; j < 3; j++) {
        size_t max_id = max_index(id_counter, MAX_INP_NUM);
        res *= max_id;
        id_counter[max_id] = 0;
    }

    free(id_counter);
    return res;
}

/* ------------------------------------------------------------------
/ part 02
------------------------------------------------------------------- */ 

size_t minimal_id(size_t *arr, size_t arr_len) {
    size_t min_value = MAX_INP_NUM, min_idx = 0;

    for (size_t i = 0; i < arr_len; i++) {
        size_t curr_val = arr[i];
        if (curr_val < min_value && curr_val > 0) {
            min_value = curr_val;
            min_idx = i;
        }
    }

    return min_idx;
}

size_t part02(size_t *part_array, size_t part_len) {
    
    size_t *id_counter = calloc(MAX_INP_NUM, sizeof *id_counter);
    if (id_counter == NULL) {
        return 0;
    }

    for (size_t i = 0; i < part_len; i++) {
        size_t cur_id = part_array[i];
        id_counter[cur_id]++;
    }

    size_t res = 1;
    for (size_t j = 0; j < 3; j++) {
        size_t min_id = minimal_id(id_counter, MAX_INP_NUM);
        res *= min_id;
        id_counter[min_id] = 0;
    }

    free(id_counter);
    return res;
}

/* ------------------------------------------------------------------
/ main entry point
------------------------------------------------------------------- */ 

int main(void) {
    size_t arr_len = 0;
    size_t *part_array = read_input("input.txt", &arr_len);
    if (part_array == NULL) {
        exit(EXIT_FAILURE);
    }

    size_t result01 = part01(part_array, arr_len);
    printf("part01: %zu\n", result01);
    
    size_t result02 = part02(part_array, arr_len);
    printf("part02: %zu\n", result02);
    
    free(part_array);
    part_array = NULL;
    exit(EXIT_SUCCESS);
}