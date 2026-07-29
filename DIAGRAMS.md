# System diagrams

## Current state

```mermaid
flowchart LR
    subgraph Clients
        A[yfinance]
        B[FMP]
		C[NewsAPI]
		D[Finnhub]
    end

    subgraph Ingestion
        E[API gateway]
        F[Normalise to models]
    end
	
	G[(Iceberg warehouse)]

    subgraph Transformation
        H[Create database]
    end
	
	I[(DuckDB database)]

	subgraph User interface
		J[Analyse data]	
	end

    A --> E
    B --> E
    C --> E
    D --> E
    E --> F
	F --> G
	G --> H
	H --> I
	I --> J
```

## Goal state

```mermaid
flowchart LR
    subgraph Clients
        A[yfinance]
        B[FMP]
		C[NewsAPI]
		D[Finnhub]
		E[GDELT]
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

