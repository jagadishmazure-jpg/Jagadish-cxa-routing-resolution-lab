def outcome(context_carried, acted_across_systems, confirmed):
    return 'resolved' if context_carried and acted_across_systems and confirmed else 'routed'
