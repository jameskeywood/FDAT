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
	
	E[Scheduler]

    subgraph Ingestion
        F[API gateway]
        G[Normalise to models]
    end
	
	H[(Iceberg warehouse)]
	
	subgraph Machine learning
		I[Sentiment calculation]
	end

    subgraph Transformation
        J[Create database]
    end
	
	K[(DuckDB database)]

	subgraph User interface
		L[Analyse data]	
	end

    A <--> E
    B <--> E
    C <--> E
    D <--> E
    E --> F
    F --> G
	F --> I
	G --> H
	H --> J
	I --> G
	J --> K
	K --> L	
```

## Goal state

```mermaid
flowchart LR
    subgraph History clients
        A[yfinance]
        B[FMP]
		C[NewsAPI]
		D[Finnhub]
		E[GDELT]
    end
	
	F[Scheduler]

    subgraph Ingestion
        G[API gateway]
        H[Normalise to models]
    end
	
	subgraph Live clients
		I[Price]
		J[News]
		K[Event listener]	
	end
	
	L[(Iceberg warehouse)]
	
	subgraph Machine learning
		M[Sentiment calculation]
		N[Train on data]
		O[ML model]
	end
	
	subgraph Transactions
		P[Load manual transactions]
		Q[Transaction API]
	end
	
	R[Exchange]

	subgraph User interface
		S[Analyse data]	
	end

    A <--> F
    B <--> F
    C <--> F
    D <--> F
    E <--> F	
    F --> G
	G --> H
	G --> M
	H --> L
	I --> K
	J --> K
	K --> O
	L --> N
	L --> S
	M --> H
	N --> O
	O --> Q
	P --> L
	Q --> L
	Q --> R	
```

