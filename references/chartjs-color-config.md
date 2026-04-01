# Chart.js カラー設定リファレンス

HTMLスライド（`html`モード）でChart.jsを使用する際のカラー設定例。

## テーマ別 Chart.js カラー配列

スライドのChart.jsグラフでは、テーマに応じた以下のカラー配列を使用する。

### Blue テーマ
```javascript
const colors = ['#0017C1', '#3460FB', '#7096F8', '#C5D7FB', '#E8F1FE'];
const negative = '#FE3939';
```

### LightBlue テーマ
```javascript
const colors = ['#0055AD', '#008BF2', '#57B8FF', '#C0E4FF', '#F0F9FF'];
const negative = '#FE3939';
```

### Cyan テーマ
```javascript
const colors = ['#006F83', '#00A3BF', '#2BC8E4', '#99F2FF', '#E9F7F9'];
const neutral = '#666666';
```

### Green テーマ
```javascript
const colors = ['#115A36', '#259D63', '#51B883', '#9BD4B5', '#E6F5EC'];
const neutral = '#666666';
```

### Orange テーマ
```javascript
const colors = ['#AC3E00', '#FB5B01', '#FF8D44', '#FFC199', '#FFEEE2'];
const neutral = '#666666';
```

### Red テーマ
```javascript
const colors = ['#CE0000', '#FE3939', '#FF7171', '#FFBBBB', '#FDEEEE'];
const neutral = '#666666';
```

### SolidGray テーマ
```javascript
const colors = ['#4D4D4D', '#767676', '#999999', '#CCCCCC', '#F2F2F2'];
const accent = '#3460FB';
```

## Chart.js 共通設定

```javascript
Chart.defaults.font.family = "'Arial', 'Helvetica', sans-serif";
Chart.defaults.font.size = 12;
Chart.defaults.color = '#000000';
Chart.defaults.plugins.legend.labels.usePointStyle = true;
```

## グラフ原点

グラフの原点は原則として0にする:
```javascript
scales: {
  y: {
    beginAtZero: true
  }
}
```
