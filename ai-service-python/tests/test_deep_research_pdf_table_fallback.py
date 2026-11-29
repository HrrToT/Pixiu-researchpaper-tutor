from core.pdf_repeated_metric_tables import verified_metric_tables
from services.deep_research.table_note_index import matched_protocols


def draw(text, x, y):
    return {'text': text, 'x': x, 'y': y, 'tokens': [{'text': text, 'x': x}]}


def test_triplet_table_checks_each_dataset_and_row_against_the_original_drawing(monkeypatch):
    from core.pdf_triplet_benchmarks import verified_triplet_tables
    from services.deep_research.named_table_scope import triplet_request_packet

    caption = 'Table 1: Results with the same number of Gaussians.'
    header = ['PSNR', '↑', '/', 'SSIM', '↑', '/', 'LPIPS', '↓']
    rows = [
        ['3DGS', '[9]-Random.', '33.42', '/', '0.97', '/', '0.04', '27.89', '/', '0.84', '/', '0.26'],
        ['Ours', '(Random)', '33.85', '/', '0.97', '/', '0.04', '29.58', '/', '0.89', '/', '0.19'],
        ['Ours', '(SfM)', '33.90', '/', '0.97', '/', '0.03', '29.83', '/', '0.89', '/', '0.19'],
    ]
    drawn = [draw(caption, 23, 27), draw('NeRF Synthetic [1]', 93, 60), draw('MipNeRF 360 [2]', 172, 60)]
    for offset in (0, 80):
        drawn.extend(draw(token, 100 + offset + 7*i, 70) for i, token in enumerate(header))
    xs = [30, 50, 95, 107, 116, 130, 142, 175, 187, 196, 210, 222]
    for y, row in zip((83, 93, 103), rows, strict=True):
        drawn.extend(draw(token, x, y) for x, token in zip(xs, row, strict=True))
    monkeypatch.setattr('core.pdf_triplet_benchmarks.drawing_runs', lambda _: drawn)
    monkeypatch.setattr('core.pdf_triplet_benchmarks.horizontal_rules', lambda _: [(29, 250, y) for y in (50, 75, 109)])
    text = '\n'.join([caption, 'NeRF Synthetic [1] MipNeRF 360 [2]', ' '.join(header * 2),
                      *(' '.join(row) for row in rows)])
    table, = verified_triplet_tables({}, text)
    projected = triplet_request_packet(table['tableData'], {
        'question': '核对表 1 的 MipNeRF 360，原始 3DGS 和作者方法随机初始化的 PSNR 与 LPIPS。'})
    assert projected == {'groups': [['MipNeRF 360', ['PSNR', 'SSIM', 'LPIPS']]], 'rows': [
        [2, '3DGS / random', ['27.89', '0.84', '0.26']], [3, 'Ours / random', ['29.58', '0.89', '0.19']],
    ]}
    altered, = verified_triplet_tables({}, text.replace('29.58', '29.72'))
    assert not any(row[1] == 'Ours / random' for row in altered['tableData']['rows'])
    assert not verified_triplet_tables({}, text.replace('MipNeRF 360 [2]', 'Another Dataset [2]'))


def test_detection_table_retains_primary_ap_and_printed_training_groups(monkeypatch):
    from core.pdf_detection_tables import verified_detection_tables

    caption = 'Table 1: Detection benchmark on COCO val2017.'
    original_group = 'End-to-end Real-time Object Detectors'
    pretrained_group = original_group + ' (Pretrained on Objects365)'
    baseline = ['Baseline-L', '42M', '136', '9.15', '53.4', '71.6', '57.4', '36.1', '57.9', '70.8']
    own = ['Detector-L', '(Ours)', '31M', '91', '8.07', '54.0', '71.6', '58.4', '36.5', '58.0', '71.9']
    pretrained = [*own[:5], '57.1', *own[6:]]
    header = ['Model', '#Params.', 'GFLOPs', 'Latency', '(ms)', *(['AP'] * 6)]
    header_x = [113, 186, 227, 268, 297, 323, 354, 385, 416, 447, 478]
    value_x = [194, 238, 283, 326, 357, 388, 419, 450, 481]
    drawn = [draw(caption, 119, 98), draw(original_group, 113, 141),
             draw(pretrained_group, 113, 200)]
    for tokens, x, y in [(header, header_x, 126), (baseline, [113, *value_x], 152),
                         (own, [113, 153, *value_x], 165), (pretrained, [113, 153, *value_x], 211)]:
        drawn.extend(draw(value, column, y) for value, column in zip(tokens, x, strict=True))
    monkeypatch.setattr('core.pdf_detection_tables.drawing_runs', lambda _: drawn)
    monkeypatch.setattr('core.pdf_detection_tables.horizontal_rules', lambda _: [(108, 504, 134), (108, 504, 191)])
    text = '\n'.join([caption, 'Model #Params. GFLOPs Latency (ms) APvalAPval', '50 APval',
                      '75 APval', 'S APval', 'M APval', 'L', original_group,
                      ' '.join(baseline), ' '.join(own), pretrained_group, ' '.join(pretrained)])
    result, = verified_detection_tables({}, text)
    assert result['tableData']['groups'] == [['', ['Latency (ms)', 'APval']]]
    rows = result['tableData']['rows']
    assert [(label, values) for _, label, values in rows] == [
        ('Baseline-L / ' + original_group, ['9.15', '53.4']),
        ('Detector-L (Ours) / ' + original_group, ['8.07', '54.0']),
        ('Detector-L (Ours) / ' + pretrained_group, ['8.07', '57.1']),
    ]
    changed, = verified_detection_tables({}, text.replace('9.15 53.4', '9.15 71.6', 1))
    assert changed['tableData']['rows'] == rows[1:]
    copied, = verified_detection_tables({}, text.replace('8.07 54.0', '8.07 57.1', 1))
    assert copied['tableData']['rows'] == [rows[0], rows[2]]
    monkeypatch.setattr('core.pdf_detection_tables.horizontal_rules', lambda _: [(108, 504, 134)])
    assert not verified_detection_tables({}, text)


def test_pdf_only_table_requires_same_group_headers_and_matching_drawn_rows(monkeypatch):
    runs = [draw('Dataset A', 185, 54), draw('Dataset B', 285, 54),
            draw('FPS', 170, 61), draw('Size', 220, 61), draw('FPS', 270, 61), draw('Size', 320, 61),
            draw('Base', 132, 69), draw('100', 170, 69), draw('50MB', 220, 69),
            draw('150', 270, 69), draw('60MB', 320, 69),
            draw('Ours', 132, 76), draw('200', 170, 76), draw('20MB', 220, 76),
            draw('230', 270, 76), draw('30MB', 320, 76),
            draw('Table 1: Comparison.', 132, 94)]
    monkeypatch.setattr('core.pdf_repeated_metric_tables.drawing_runs', lambda _: runs)
    monkeypatch.setattr('core.pdf_model_table.horizontal_rules', lambda _: [(130, 355, 45), (130, 355, 85)])
    text = ('Methods Dataset A Dataset B\nFPS↑ Size↓ FPS↑ Size↓\n'
            'Base 100 50MB 150 60MB\nOurs 200 20MB 230 30MB\nTable 1: Comparison.')
    table, = verified_metric_tables({}, text)
    assert table['number'] == '1'
    assert table['tableData'] == {
        'groups': [['Dataset A', ['FPS', 'Size']], ['Dataset B', ['FPS', 'Size']]],
        'rows': [[2, 'Base', ['100', '50MB', '150', '60MB']], [3, 'Ours', ['200', '20MB', '230', '30MB']]],
    }
    assert table['metricDirections'] == ('↑', '↓', '↑', '↓')
    assert not verified_metric_tables({}, text.replace('200 20MB', '20MB 200'))
    assert not verified_metric_tables({'/Rotate': 90}, text)


def test_directional_pdf_headers_retain_original_rows_and_remain_searchable():
    from services.deep_research.local_sources import LocalTaskRetriever, _include_metric_tables

    table = {'number': '1', 'caption': 'Table 1: Measurements.',
             'tableData': {'groups': [['Data', ['FPS', 'PSNR']]],
                           'rows': [[2, 'Reference', ['10', '27']], [3, 'Ours', ['20', '26']]]},
             'metricDirections': ('↑', '↑')}
    material = {'contentHash': 'hash', 'versionId': 'version'}
    page = {'page': 1, 'text': '', 'verifiedTables': [table]}
    old, = LocalTaskRetriever._pdf_passages('paper', material, [page], record={})
    revised, = LocalTaskRetriever._pdf_passages('paper', material, [page],
        record={'comparisonBenchmarkSpeedScopeContractVersion': 7})
    assert old['tableData'] == table['tableData']
    assert revised['tableData']['groups'] == [['Data', ['FPS↑', 'PSNR↑']]]
    assert revised['tableData']['rows'] == old['tableData']['rows']
    assert _include_metric_tables([], [revised], 'PSNR', {'PSNR'}, 2, marked_headers=True) == [revised]


def test_split_resolution_groups_and_wider_caption_preserve_physical_column_identity(monkeypatch):
    labels = [['503', '×', '381', 'Resolution'], ['1006', '×', '762', 'Resolution']]
    columns = [170, 196, 222, 248, 280, 306, 332, 358]
    metrics = ['FPS', 'PSNR', 'SSIM', 'LPIPS'] * 2
    base_values = ['10', '20', '0.6', '0.4', '12', '21', '0.5', '0.5']
    own_values = ['18', '25', '0.7', '0.3', '16', '24', '0.6', '0.4']
    runs = [
        *[draw(token, x, 54) for tokens, start in zip(labels, (174, 284), strict=True)
          for token, x in zip(tokens, range(start, start + 48, 12), strict=True)],
        *[draw(metric, x, 61) for metric, x in zip(metrics, columns, strict=True)],
        draw('Base', 132, 69),
        *[draw(value, x, 69) for value, x in zip(base_values, columns, strict=True)],
        draw('Ours', 132, 76),
        *[draw(value, x, 76) for value, x in zip(own_values, columns, strict=True)],
        draw('Table 1.', 55, 94), draw('Resolution comparison.', 155, 94),
    ]
    monkeypatch.setattr('core.pdf_repeated_metric_tables.drawing_runs', lambda _: runs)
    monkeypatch.setattr('core.pdf_model_table.horizontal_rules', lambda _: [(130, 390, 45), (130, 390, 85)])
    text = ('Methods503×381Resolution 1006×762Resolution\n'
            'FPS↑ PSNR↑ SSIM↑ LPIPS↓ FPS↑ PSNR↑ SSIM↑ LPIPS↓\n'
            + 'Base ' + ' '.join(base_values) + '\nOurs ' + ' '.join(own_values)
            + '\nTable 1. Resolution comparison.')
    table, = verified_metric_tables({}, text)
    assert table['tableData']['groups'] == [
        ['503 × 381 Resolution', metrics[:4]], ['1006 × 762 Resolution', metrics[4:]]]
    assert table['tableData']['rows'][-1] == [3, 'Ours', own_values]
    assert not verified_metric_tables({}, text.replace('503×381', '503×999'))
    assert not verified_metric_tables({}, text.replace('Resolution comparison.', 'Unrelated caption.'))


def test_efficiency_table_keeps_only_complete_physically_bound_rows(monkeypatch):
    header = 'Method FPS Time GPU Mem PSNR↑ LPIPS↓ SSIM↑'
    caption = 'Table 3. Runtime measurements.'
    complete = 'Ours 300 3.5 min 2 GB 19.12 0.294 0.591'
    incomplete = '24 GB 19.71 0.322 0.603'
    runs = [
        *[draw(token, x, 80) for token, x in zip(
            ('Method', 'FPS', 'Time', 'GPU', 'Mem', 'PSNR', '↑', 'LPIPS', '↓', 'SSIM', '↑'),
            (55, 115, 143, 169, 184, 206, 222, 234, 251, 262, 277), strict=True)],
        *[draw(token, x, 94) for token, x in zip(
            ('24', 'GB', '19.71', '0.322', '0.603'), (174, 183, 208, 236, 264), strict=True)],
        *[draw(token, x, 105) for token, x in zip(
            complete.split(), (55, 116, 140, 150, 176, 181, 208, 236, 264), strict=True)],
        draw(caption, 52, 124),
    ]
    monkeypatch.setattr('core.pdf_repeated_metric_tables.drawing_runs', lambda _: runs)
    monkeypatch.setattr('core.pdf_model_table.horizontal_rules', lambda _: [(50, 285, 72), (50, 285, 110)])
    text = '\n'.join((header, incomplete, complete, caption))
    assert not verified_metric_tables({}, text)
    table, = verified_metric_tables({}, text, include_efficiency=True)
    assert table == {'number': '3', 'caption': caption, 'tableData': {
        'groups': [['', ['FPS', 'Time', 'GPU Mem', 'PSNR↑', 'LPIPS↓', 'SSIM↑']]],
        'rows': [[3, 'Ours', ['300', '3.5 min', '2 GB', '19.12', '0.294', '0.591']]],
    }}
    assert not verified_metric_tables({}, text.replace('300 3.5 min', '3.5 min 300'), include_efficiency=True)
    assert not verified_metric_tables({}, text.replace(caption, 'Table 3. Unrelated.'), include_efficiency=True)
    assert not verified_metric_tables({}, text.replace(complete, complete + '\n' + complete), include_efficiency=True)


def test_preceding_caption_with_mixed_arrows_requires_physical_row_and_column_matches(monkeypatch):
    runs = [draw('Table 1. Comparison.', 132, 34),
            draw('Dataset A', 185, 58), draw('Dataset B', 285, 58),
            draw('FPS', 170, 66), draw('SSIM', 220, 66), draw('FPS', 270, 66), draw('SSIM', 320, 66),
            draw('Base', 132, 74), draw('100', 170, 74), draw('0.8', 220, 74),
            draw('150', 270, 74), draw('0.7', 320, 74),
            draw('Ours', 132, 83), draw('200', 170, 83), draw('0.9', 220, 83),
            draw('230', 270, 83), draw('0.8', 320, 83)]
    monkeypatch.setattr('core.pdf_repeated_metric_tables.drawing_runs', lambda _: runs)
    monkeypatch.setattr('core.pdf_model_table.horizontal_rules', lambda _: [(130, 355, 69)])
    text = ('Table 1. Comparison.\nDataset Dataset A Dataset B\nMethod|Metric FPS 𝑆𝑆𝐼𝑀↑ FPS 𝑆𝑆𝐼𝑀↑\n'
            'Base 100 0.8 150 0.7\nOurs 200 0.9 230 0.8\nFigure 1 illustrates a scene.')
    assert not verified_metric_tables({}, text)
    table, = verified_metric_tables({}, text, include_preceding_captions=True)
    assert table['tableData'] == {
        'groups': [['Dataset A', ['FPS', 'SSIM']], ['Dataset B', ['FPS', 'SSIM']]],
        'rows': [[2, 'Base', ['100', '0.8', '150', '0.7']], [3, 'Ours', ['200', '0.9', '230', '0.8']]],
    }
    assert 'metricDirections' not in table
    assert not verified_metric_tables({}, text.replace('200 0.9', '0.9 200'), include_preceding_captions=True)
    assert not verified_metric_tables({}, text.replace('100 0.8', '100†0.8'), include_preceding_captions=True)


def test_multiple_markers_require_one_visible_baseline_twin_and_one_explicit_note():
    labels = ['Base', 'Base∗', 'Another∗', 'Ours']
    rows = [[index, label, [str(index)]] for index, label in enumerate(labels, 2)]
    table = {
        'evidenceId': 'table', 'location': {'tableColumnMappingUnverified': False},
        'quote': '\n'.join(f'Table row {n}: {label} | {values[0]}' for n, label, values in rows),
        'tableData': {'groups': [['Dataset', ['FPS']]], 'rows': rows},
    }
    note = {'evidenceId': 'note',
            'quote': 'We re-trained Base and Another using original code on our GPU, with results marked by ∗.'}
    owners = {'table': ('paper', 'v1'), 'note': ('paper', 'v1')}
    assert matched_protocols([table, note], owners) == {'table': {'rowNumber': 3, 'noteEvidenceId': 'note'}}
    assert not matched_protocols([{**table, 'location': {}}, note], owners)
    assert not matched_protocols([table, {**note, 'quote': note['quote'].replace('Base and ', '')}], owners)
    assert not matched_protocols([table, note], {**owners, 'note': ('paper', 'v2')})
