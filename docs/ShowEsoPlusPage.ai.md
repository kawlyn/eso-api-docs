+++
title = "ShowEsoPlusPage"
api_version = "101051"
category = "General"
+++

# ShowEsoPlusPage

Opens the Eso Plus page in the user interface when triggered by a subscription notification.

## Signature

```lua
ShowEsoPlusPage([MarketOpenOperation|#MarketOpenOperation] source)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| source | MarketOpenOperation|#MarketOpenOperation | The operation context, typically a notification type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ShowEsoPlusPage(MARKET_OPEN_OPERATION_NOTIFICATION)
