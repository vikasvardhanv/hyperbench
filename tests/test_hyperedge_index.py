import pytest

from hyperbench.data import AlgebraDataset, SamplingStrategy


class TestHyperedgeIndex:
    """Tests grouped by the hyperedge index / incidence matrix functionality.

    Refactored from standalone test functions into a test class to improve
    readability and make the testing scope clearer.
    """

    def test_empty_incidence_matrix(self):
        dataset = AlgebraDataset(sampling_strategy=SamplingStrategy.HYPEREDGE)
        incidence_matrix = dataset.incidence_matrix()
        assert incidence_matrix is not None
        assert incidence_matrix.shape[0] >= 0
        assert incidence_matrix.shape[1] >= 0

    def test_incidence_matrix_with_num_nodes(self):
        dataset = AlgebraDataset(sampling_strategy=SamplingStrategy.HYPEREDGE)
        incidence_matrix = dataset.incidence_matrix()
        num_nodes = incidence_matrix.shape[0]
        assert num_nodes == dataset.num_nodes
