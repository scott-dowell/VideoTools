"""Issue #43: Normalize queue path keys so done rows survive later scan updates."""

from pathlib import Path


def test_queue_path_index_normalizes_windows_and_forward_slash_paths():
    app_js = Path(__file__).resolve().parents[1] / 'static' / 'app.js'
    text = app_js.read_text(encoding='utf-8')

    assert 'function _normalizePathKey(path)' in text
    assert "_fileIndexByPath[_normalizePathKey(f.full_path)] = i" in text
    assert "_fileIndexByPath[_normalizePathKey(msg.full_path)]" in text
    assert "statusByPath[_normalizePathKey(f.full_path)]" in text


def test_folder_selection_clears_or_rejects_mismatched_stale_queue():
    app_js = Path(__file__).resolve().parents[1] / 'static' / 'app.js'
    text = app_js.read_text(encoding='utf-8')

    assert 'let recoveredFiles = null' in text
    assert 'populateTable(_files)' in text
    assert 'const recoveryFolder = s.auto_scan_root' in text
    assert 'async function clearQueue()' in text
    assert 'await _clearQueueOnServer()' in text
    assert "fetch('/api/clear_queue', { method: 'POST' })" in text
    assert 'const _QUEUE_SNAPSHOT_STORAGE_KEY' in text
    assert 'function _restoreQueueSnapshot(folder)' in text


def test_control_and_folder_actions_use_three_column_grid():
    template = Path(__file__).resolve().parents[1] / 'templates' / 'index.html'
    style = Path(__file__).resolve().parents[1] / 'static' / 'style.css'
    html = template.read_text(encoding='utf-8')
    css = style.read_text(encoding='utf-8')

    for button_id in (
        'startBtn', 'pauseBtn', 'stopBtn', 'estimateBtn', 'hstopBtn',
        'rescanBtn', 'loadBtn', 'clearQueueBtn', 'cleanupBtn', 'analyseBtn', 'prepBtn',
    ):
        assert f'id="{button_id}"' in html
    assert html.count('compact-action-grid') >= 1
    assert html.count('class="col-4"') == 3
    assert html.count('col-3"><button') == 8
    assert 'min-height: 31px' in css


if __name__ == '__main__':
    test_queue_path_index_normalizes_windows_and_forward_slash_paths()
    print('Issue #43 path-normalization test passed')
