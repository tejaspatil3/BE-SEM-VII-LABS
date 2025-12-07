import java.util.Arrays;

/**
 * A standard, single-threaded implementation of the Merge Sort algorithm.
 */
public class MergeSort {

    /**
     * The main method that sorts the given array using merge sort.
     * This is the entry point for the user.
     *
     * @param arr The array of integers to be sorted.
     */
    public void sort(int[] arr) {
        if (arr == null || arr.length <= 1) {
            return; // Already sorted
        }
        mergeSort(arr, 0, arr.length - 1);
    }

    /**
     * The recursive helper function that divides the array and calls the merge function.
     *
     * @param arr   The array being sorted.
     * @param left  The starting index of the subarray.
     * @param right The ending index of the subarray.
     */
    private void mergeSort(int[] arr, int left, int right) {
        if (left < right) {
            // Find the middle point to divide the array into two halves
            int mid = left + (right - left) / 2;

            // Recursively sort the two halves
            mergeSort(arr, left, mid);
            mergeSort(arr, mid + 1, right);

            // Merge the sorted halves
            merge(arr, left, mid, right);
        }
    }

    /**
     * Merges two sorted subarrays into a single sorted subarray.
     * First subarray is arr[left..mid]
     * Second subarray is arr[mid+1..right]
     *
     * @param arr   The main array.
     * @param left  The starting index of the first subarray.
     * @param mid   The ending index of the first subarray.
     * @param right The ending index of the second subarray.
     */
    private void merge(int[] arr, int left, int mid, int right) {
        // Find sizes of two subarrays to be merged
        int n1 = mid - left + 1;
        int n2 = right - mid;

        // Create temporary arrays
        int[] leftArray = new int[n1];
        int[] rightArray = new int[n2];

        // Copy data to temporary arrays
        System.arraycopy(arr, left, leftArray, 0, n1);
        System.arraycopy(arr, mid + 1, rightArray, 0, n2);

        // --- Merge the temporary arrays ---

        // Initial indexes of the two subarrays
        int i = 0, j = 0;

        // Initial index of the merged subarray
        int k = left;

        // Merge the arrays by comparing elements
        while (i < n1 && j < n2) {
            if (leftArray[i] <= rightArray[j]) {
                arr[k] = leftArray[i];
                i++;
            } else {
                arr[k] = rightArray[j];
                j++;
            }
            k++;
        }

        // Copy remaining elements of leftArray[], if any
        while (i < n1) {
            arr[k] = leftArray[i];
            i++;
            k++;
        }

        // Copy remaining elements of rightArray[], if any
        while (j < n2) {
            arr[k] = rightArray[j];
            j++;
            k++;
        }
    }

    // Main method to test the implementation
    public static void main(String[] args) {
        int[] data = {12, 11, 13, 5, 6, 7, -2, 30, 1};
        System.out.println("Original array: " + Arrays.toString(data));

        MergeSort sorter = new MergeSort();
        sorter.sort(data);

        System.out.println("Sorted array:   " + Arrays.toString(data));
    }
}