+++
title = "RequestShowMarketChapterUpgrade"
api_version = "101051"
category = "General"
+++

# RequestShowMarketChapterUpgrade

Triggers the display of the market chapter upgrade dialog.

## Signature

```lua
RequestShowMarketChapterUpgrade([MarketOpenOperation|#MarketOpenOperation] source, integer chapterUpgradeId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| source | [MarketOpenOperation|#MarketOpenOperation] | The source of the market open operation. |
| chapterUpgradeId | integer | The ID of the chapter upgrade to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestShowMarketChapterUpgrade(marketOpenSource, chapterUpgradeId)
