# System diagrams

## Current state

```mermaid
flowchart LR
    subgraph Clients
        A[yfinance]
        B[FMP]
    end

    subgraph Ingestion
        C[API gateway]
        D[Normalise to models]
    end
	
	E[(Iceberg warehouse)]

    subgraph Transformation
        F[Create database]
    end
	
	G[(DuckDB database)]

	subgraph User interface
		H[Analyse data]	
	end

    A --> C
    B --> C
    C --> D
	D --> E
	E --> F
	F --> G
	G --> H
```

## Goal state

```mermaid
flowchart LR
    subgraph Clients
        A[yfinance]
        B[FMP]
		C[GDELT]
		D[NewsAPI]
		E[Finnhub]
    end

    subgraph Ingestion
        F[Event listener]
        G[Normalise to models]
    end
	
	H[(Iceberg warehouse)]
	
	subgraph Machine learning
		I[Train on data]
		J[ML model]
	end
	
	subgraph Transactions
		K[Load manual transactions]
		L[Transaction API]
	end

	subgraph User interface
		M[Analyse data]	
	end

    A --> F
    B --> F
    C --> F
    D --> F
    E --> F	
	F --> G
	F --> J
	G --> H
	H --> I
	H --> M
	I --> J	
	J --> L
	K --> H
	L --> H	
```

