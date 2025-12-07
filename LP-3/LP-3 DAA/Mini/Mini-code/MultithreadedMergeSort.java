import java.util.Arrays;

/**
 * A multithreaded implementation of the Merge Sort algorithm.
 * This class uses threading to sort the two halves of the array in parallel.
 */
public class MultithreadedMergeSort {

    /**
     * The public method to start the sorting process.
     * It creates the initial thread and waits for it to complete.
     *
     * @param arr The array of integers to be sorted.
     */
    public void sort(int[] arr) {
        if (arr == null || arr.length <= 1) {
            return;
        }
        // Create the root sorting task
        SortTask rootTask = new SortTask(arr, 0, arr.length - 1);
        rootTask.start(); // Start the sorting in a new thread
        try {
            rootTask.join(); // Wait for the root thread to finish
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt(); // Restore interrupted status
            e.printStackTrace();
        }
    }

    /**
     * The core sorting logic encapsulated in a Thread class.
     */
    private static class SortTask extends Thread {
        // If the array size is below this, we sort it sequentially.
        private static final int THRESHOLD = 1000;
        private final int[] arr;
        private final int left;
        private final int right;

        SortTask(int[] arr, int left, int right) {
            this.arr = arr;
            this.left = left;
            this.right = right;
        }

        @Override
        public void run() {
            // If the subarray is small, use a standard sort for efficiency.
            if (right - left + 1 <= THRESHOLD) {
                Arrays.sort(arr, left, right + 1);
                return;
            }

            // Find the middle point to divide the array
            int mid = left + (right - left) / 2;

            // Create two sub-tasks for the two halves
            SortTask leftTask = new SortTask(arr, left, mid);
            SortTask rightTask = new SortTask(arr, mid + 1, right);

            // Start both tasks to run in parallel
            leftTask.start();
            rightTask.start();

            try {
                // Wait for both sub-tasks to complete
                leftTask.join();
                rightTask.join();
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                e.printStackTrace();
            }
            
            // Merge the sorted halves
            merge(arr, left, mid, right);
        }
    }

    /**
     * The merge method is identical to the one in the single-threaded version.
     * It merges two sorted subarrays into a single sorted subarray.
     */
    private static void merge(int[] arr, int left, int mid, int right) {
        int n1 = mid - left + 1;
        int n2 = right - mid;

        int[] leftArray = new int[n1];
        int[] rightArray = new int[n2];

        System.arraycopy(arr, left, leftArray, 0, n1);
        System.arraycopy(arr, mid + 1, rightArray, 0, n2);

        int i = 0, j = 0;
        int k = left;

        while (i < n1 && j < n2) {
            if (leftArray[i] <= rightArray[j]) {
                arr[k++] = leftArray[i++];
            } else {
                arr[k++] = rightArray[j++];
            }
        }

        while (i < n1) {
            arr[k++] = leftArray[i++];
        }

        while (j < n2) {
            arr[k++] = rightArray[j++];
        }
    }

    // Main method to test the implementation
    public static void main(String[] args) {
        int[] data = {12, 11, 13, 5, 6, 7, -2, 30, 1, 9, 88, 45, -10};
        System.out.println("Original array: " + Arrays.toString(data));

        MultithreadedMergeSort sorter = new MultithreadedMergeSort();
        sorter.sort(data);

        System.out.println("Sorted array:   " + Arrays.toString(data));
    }
}